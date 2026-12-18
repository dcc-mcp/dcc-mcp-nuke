from __future__ import annotations

import importlib.util
import struct
import sys
import zlib
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
import yaml

from dcc_mcp_nuke import preview as preview_module
from dcc_mcp_nuke import splat

SKILL_ROOT = Path(__file__).parents[1] / "src" / "dcc_mcp_nuke" / "skills" / "nuke-splat"


class Knob:
    def __init__(self, value):
        self.current = value

    def setValue(self, value):
        self.current = value

    def value(self):
        return self.current

    def Class(self):
        return "File_Knob"


class Node:
    def __init__(self, host, node_class, parent, name=None, inputs=(), **knobs):
        self.host = host
        self.node_class = node_class
        self.parent_node = parent
        self._name = name or node_class + str(len(host.graph))
        self.selected = False
        self.input_nodes = list(inputs)
        self._knobs = {key: value if isinstance(value, Knob) else Knob(value) for key, value in knobs.items()}
        self.children = []
        host.graph.append(self)
        if parent is not None:
            parent.children.append(self)

    @property
    def values(self):
        return {key: knob.current for key, knob in self._knobs.items()}

    def __getitem__(self, name):
        if name not in self._knobs:
            self._knobs[name] = Knob("")
        return self._knobs[name]

    def __enter__(self):
        self.previous = self.host.context
        self.host.context = self
        return self

    def __exit__(self, *_args):
        self.host.context = self.previous

    def name(self):
        return self._name

    def setName(self, name, **_kwargs):
        self._name = name

    def fullName(self):
        if self.parent_node is self.host.root_node:
            return self._name
        return self.parent_node.fullName() + "." + self._name

    def Class(self):
        return self.node_class

    def knobs(self):
        return dict(self._knobs)

    def parent(self):
        return self.parent_node

    def isSelected(self):
        return self.selected

    def setSelected(self, value):
        self.selected = value

    def setXYpos(self, x, y):
        self.xpos, self.ypos = x, y

    def setInput(self, index, node):
        while len(self.input_nodes) <= index:
            self.input_nodes.append(None)
        self.input_nodes[index] = node
        return True

    def input(self, index):
        return self.input_nodes[index]

    def getTransform(self):
        return None


def _png(width, height):
    def chunk(kind, body):
        return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))

    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress((b"\0" + b"\x40\x40\x40" * width) * height))
        + chunk(b"IEND", b"")
    )


@pytest.fixture
def splat_file(tmp_path):
    path = tmp_path / "scan.ply"
    path.write_bytes(b"ply\nformat binary_little_endian 1.0\nend_header\n")
    return path


@pytest.fixture
def host(monkeypatch, splat_file):
    nuke = SimpleNamespace(
        graph=[],
        context=None,
        current_frame=12,
        NUKE_VERSION_STRING="17.0v2",
        env={"nukex": False, "studio": False},
        reader_class="SplatReader",
    )
    root = Node(nuke, "Root", None, name="Root")
    nuke.root_node = root
    nuke.context = root
    root.dirty = False
    root.proxy_mode = True
    root.proxy = lambda: root.proxy_mode
    root.modified = lambda: root.dirty
    root.setProxy = lambda value: setattr(root, "proxy_mode", value)
    root.setModified = lambda value: setattr(root, "dirty", value)
    nuke.root = lambda: root
    nuke.allNodes = lambda recurseGroups=True: [node for node in nuke.graph if node is not root]
    nuke.toNode = lambda name: next((node for node in nuke.graph if node is not root and node.fullName() == name), None)
    nuke.Undo = SimpleNamespace(disable=MagicMock(), enable=MagicMock())

    def frame(value=None):
        if value is not None:
            nuke.current_frame = value
        return nuke.current_frame

    nuke.frame = frame

    def create(kind, **kwargs):
        root.dirty = True
        for node in nuke.graph:
            node.selected = False
        return Node(nuke, kind, parent=nuke.context, **kwargs)

    def create_node(node_class, inpanel=False):
        assert inpanel is False
        if node_class != nuke.reader_class:
            raise RuntimeError(f"{node_class}: Unknown command")
        return create(node_class, file="", pointSize=1.0, pointCount=120000)

    nuke.createNode = create_node

    def create_stub(kind, **kwargs):
        return create(kind, **kwargs)

    nuke.nodes = SimpleNamespace(
        **{
            kind: (lambda kind=kind, **kwargs: create_stub(kind, **kwargs))
            for kind in ("SplatReader", "Input", "SplatRender", "Reformat", "Write", "Group")
        }
    )

    def delete(node):
        for child in list(node.children):
            delete(child)
        nuke.graph.remove(node)
        if node.parent_node is not None:
            node.parent_node.children.remove(node)

    nuke.delete = delete

    def execute(write, first, last, increment):
        assert first == last and increment == 1
        assert write.values["file_type"] == "png" and write.values["raw"] is True
        Path(write.values["file"]).write_bytes(_png(256, 256))

    nuke.execute = execute

    # Provide a native reader class on nuke.nodes for the capability probe.
    nuke.nodes.SplatReader = lambda **kwargs: create("SplatReader", **kwargs)

    monkeypatch.setitem(sys.modules, "nuke", nuke)
    yield nuke
    preview_module._cleanup_all()


def test_server_loads_splat_skill_and_registers_all_tools():
    from dcc_mcp_nuke.dispatcher import NukeDispatcher
    from dcc_mcp_nuke.server import NukeMcpServer

    monkeypatch = pytest.MonkeyPatch()
    monkeypatch.setattr(NukeDispatcher, "start", lambda _self: None)
    monkeypatch.setattr(NukeDispatcher, "stop", lambda _self: None)
    try:
        server = NukeMcpServer(port=0)
        try:
            server.register_builtin_actions()
            assert server.load_skill("nuke-splat") is True
            actions = {item["name"]: item for item in server.list_actions()}
            for name in (
                "nuke_splat__probe_splat_capability",
                "nuke_splat__import_splat_reader",
                "nuke_splat__inspect_splat",
                "nuke_splat__set_splat_file",
                "nuke_splat__render_splat_preview",
            ):
                assert name in actions
                assert actions[name]["thread_affinity"] == "main"
        finally:
            server.stop()
    finally:
        monkeypatch.undo()


def test_readme_and_family_inventory_mention_the_splat_skill():
    root = Path(__file__).parents[1]
    readme = (root / "README.md").read_text(encoding="utf-8")
    family = (root / "docs" / "family-capabilities.md").read_text(encoding="utf-8")
    assert "nuke-splat" in readme and "capability_unavailable" in readme
    assert "Gaussian splat" in family

    manifest = yaml.safe_load((SKILL_ROOT / "tools.yaml").read_text(encoding="utf-8"))
    skill_md = (SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
    for tool in manifest["tools"]:
        assert tool["name"] in skill_md


def test_skill_manifest_is_valid_and_declares_bounded_main_thread_tools():
    from dcc_mcp_core import validate_skill

    report = validate_skill(str(SKILL_ROOT))
    assert report.is_clean, [issue.message for issue in report.issues]

    manifest = yaml.safe_load((SKILL_ROOT / "tools.yaml").read_text(encoding="utf-8"))
    tools = {tool["name"]: tool for tool in manifest["tools"]}
    assert set(tools) == {
        "probe_splat_capability",
        "import_splat_reader",
        "inspect_splat",
        "set_splat_file",
        "render_splat_preview",
    }
    assert all(tool["affinity"] == "main" for tool in tools.values())
    assert all(tool["input_schema"]["additionalProperties"] is False for tool in tools.values())
    assert set(tools["render_splat_preview"]["input_schema"]["properties"]["frame_range"]["items"]) == {"type"}
    assert tools["render_splat_preview"]["timeout_hint_secs"] == 120
    assert len(list((SKILL_ROOT / "scripts").glob("*.py"))) == 5


def test_probe_and_import_create_one_reader_and_preserve_graph(host, splat_file):
    report = splat.probe_splat_capability(host)
    assert report["available"] is True and report["reader_class"] == "SplatReader"

    sentinel = Node(host, "NoOp", host.root_node, name="KeepMe")
    sentinel.selected = True
    result = splat.import_splat_reader(host, str(splat_file), name="Splat", settings={"point_size": 0.5})

    assert result["node"] == "Splat" and result["node_class"] == "SplatReader"
    assert result["splat_path"] == splat_file.resolve().as_posix()
    assert result["applied_knobs"]["file"] == splat_file.resolve().as_posix()
    assert result["applied_knobs"]["pointSize"] == 0.5
    assert [node.fullName() for node in host.allNodes()] == ["KeepMe", "Splat"]
    assert sentinel.selected and host.toNode("Splat").isSelected() is False
    assert splat.inspect_splat(host, "Splat")["splat_path"] == splat_file.resolve().as_posix()
    assert splat.inspect_splat(host, "Splat")["read_only"] is True


def test_set_splat_file_validates_and_reads_back(host, tmp_path, splat_file):
    splat.import_splat_reader(host, str(splat_file), name="Splat")
    other = tmp_path / "other.splat"
    other.write_bytes(b"splat-data")
    result = splat.set_splat_file(host, "Splat", str(other))
    assert result["readback_verified"] is True
    assert splat.inspect_splat(host, "Splat")["splat_path"] == other.resolve().as_posix()


def test_capability_unavailable_when_reader_class_missing(host, splat_file):
    del host.nodes.SplatReader
    host.reader_class = "Missing"
    report = splat.probe_splat_capability(host)
    assert report["available"] is False and report["reason"] == "splat_reader_class_unavailable"

    before = list(host.graph)
    with pytest.raises(splat.SplatError) as error:
        splat.import_splat_reader(host, str(splat_file))
    assert error.value.code == "capability_unavailable"
    assert host.graph == before


def test_capability_unavailable_when_version_too_old(host, splat_file):
    host.NUKE_VERSION_STRING = "14.1v1"
    with pytest.raises(splat.SplatError) as error:
        splat.import_splat_reader(host, str(splat_file))
    assert error.value.code == "capability_unavailable"
    assert error.value.context["reason"] == "host_version_below_minimum"


def test_generic_geo_importer_requires_nuke17_but_splatreader_does_not(host, splat_file):
    """Generic Geo importers predate splat support; dedicated readers keep the 15.0 floor."""
    # Only a Geo importer is present on a 15.0 host -> must not report splat capability.
    host.NUKE_VERSION_STRING = "15.0v1"
    host.reader_class = "GeoImport"
    del host.nodes.SplatReader
    host.nodes.GeoImport = lambda **kwargs: Node(host, "GeoImport", host.context, **kwargs)
    report = splat.probe_splat_capability(host)
    assert report["reader_class"] == "GeoImport"
    assert report["available"] is False and report["reason"] == "host_version_below_minimum"
    assert report["effective_minimum_version"] == [17, 0]
    with pytest.raises(splat.SplatError) as error:
        splat.import_splat_reader(host, str(splat_file))
    assert error.value.context["reason"] == "host_version_below_minimum"

    # Same 15.0 host exposing the dedicated reader -> still valid at 15.0.
    host.nodes.SplatReader = lambda **kwargs: Node(host, "SplatReader", host.context, **kwargs)
    host.reader_class = "SplatReader"
    assert splat.probe_splat_capability(host)["available"] is True


def test_geo_reference_uses_documented_file_path_knob(host, tmp_path, splat_file, monkeypatch):
    """GeoReference documents ``file_path``; import/inspect/repoint must use that knob."""
    host.reader_class = "GeoReference"
    del host.nodes.SplatReader
    host.nodes.GeoReference = lambda **kwargs: None  # presence for the capability probe
    assert splat._file_knob("GeoReference") == "file_path"
    assert splat._file_knob("SplatReader") == "file"
    assert splat._file_knob("GeoImport") == "file"

    def create_geo(node_class, inpanel=False):
        assert node_class == "GeoReference" and inpanel is False
        host.root_node.dirty = True
        for node in host.graph:
            node.selected = False
        # The documented importer exposes ``file_path`` and no ``file`` knob.
        return Node(host, "GeoReference", parent=host.context, file_path="", pointCount=120000)

    monkeypatch.setattr(host, "createNode", create_geo)

    result = splat.import_splat_reader(host, str(splat_file), name="GeoRef")
    assert set(result["applied_knobs"]) == {"file_path"}
    assert result["applied_knobs"]["file_path"] == splat_file.resolve().as_posix()
    node = host.toNode("GeoRef")
    assert "file_path" in node.knobs() and "file" not in node.knobs()
    assert splat.inspect_splat(host, "GeoRef")["splat_path"] == splat_file.resolve().as_posix()

    other = tmp_path / "other.splat"
    other.write_bytes(b"splat-data")
    assert splat.set_splat_file(host, "GeoRef", str(other))["readback_verified"] is True
    assert splat.inspect_splat(host, "GeoRef")["splat_path"] == other.resolve().as_posix()


@pytest.mark.parametrize("bad_path", ["scan.ply", "/missing/scan.ply", "[frame]", "", "C:/bad.exe"])
def test_input_path_validation_rejects_unsafe_paths(host, bad_path):
    with pytest.raises(splat.SplatError, match="splat_path"):
        splat.import_splat_reader(host, bad_path)


def test_non_directory_parent_returns_structured_error(monkeypatch, host, splat_file):
    """A path like ``scan.ply/sub`` must yield invalid_request, never an escaped exception.

    POSIX ``lstat`` raises NotADirectoryError for a non-directory parent while Windows
    raises FileNotFoundError. Forcing the POSIX behavior keeps this regression test
    deterministic on every platform.
    """

    def raise_not_a_directory(self):
        raise NotADirectoryError(20, "Not a directory", str(self))

    monkeypatch.setattr(Path, "lstat", raise_not_a_directory)
    assert splat._is_link(splat_file / "sub") is False
    with pytest.raises(splat.SplatError) as error:
        splat.import_splat_reader(host, str(splat_file / "sub"))
    assert error.value.code == "invalid_request"


def test_rollback_restores_graph_selection_and_dirty_state_on_failure(host, splat_file, monkeypatch):
    sentinel = Node(host, "NoOp", host.root_node, name="KeepMe")
    sentinel.selected = True
    host.root_node.dirty = False
    original_set = host.values if hasattr(host, "values") else None

    def fail_after_create(node_class, inpanel=False):
        Node(host, node_class, host.context)
        raise OSError("host failed after create")

    monkeypatch.setattr(host, "createNode", fail_after_create)
    with pytest.raises(OSError, match="host failed after create"):
        splat.import_splat_reader(host, str(splat_file))
    assert [node.fullName() for node in host.allNodes()] == ["KeepMe"]
    assert sentinel.selected and not host.root_node.dirty
    assert original_set is None


def test_render_single_frame_through_camera_and_restore_state(host, splat_file):
    splat.import_splat_reader(host, str(splat_file), name="Splat")
    camera = Node(host, "PerspectiveCamera", host.root_node, name="Cam")
    camera.selected = True
    host.source = host.toNode("Splat")
    host.source.selected = True
    host.root_node.dirty = False

    result = splat.render_splat_preview(host, "Splat", "Cam", frame=34)
    assert result["frames"] == [34] and result["camera"] == "Cam"
    assert len(result["files"]) == 1
    path = Path(result["files"][0]["file_path"])
    assert path.is_file() and path.parent.name.startswith("dcc-mcp-nuke-preview-")
    assert result["files"][0]["file_ref"]["width"] == 256
    assert [node.fullName() for node in host.allNodes()] == ["Splat", "Cam"]
    assert host.source.selected and camera.selected
    assert host.current_frame == 12 and host.root_node.proxy_mode and not host.root_node.dirty
    assert host.context is host.root_node
    host.Undo.disable.assert_called_once()
    host.Undo.enable.assert_called_once()
    assert preview_module.cleanup_preview(result["preview_id"])["removed"] is True


def test_render_graph_rasterizes_via_splat_render_and_bounds_size(host, splat_file, monkeypatch):
    """The preview must go through SplatRender and a bounded Reformat, not Scene->Write."""
    splat.import_splat_reader(host, str(splat_file), name="Splat")
    Node(host, "PerspectiveCamera", host.root_node, name="Cam")
    captured = {}

    def capture(write, first, last, increment):
        resized = write.input_nodes[0]
        rendered = resized.input_nodes[0]
        captured["write_class"] = write.Class()
        captured["resized_class"] = resized.Class()
        captured["resized_values"] = dict(resized.values)
        captured["render_class"] = rendered.Class()
        captured["render_inputs"] = [node.Class() for node in rendered.input_nodes]
        # Emit a PNG bounded by the Reformat box so final validation reflects the
        # resize that a real SplatRender->Reformat->Write graph would produce.
        size = resized.values["box_width"]
        Path(write.values["file"]).write_bytes(_png(size, size))

    monkeypatch.setattr(host, "execute", capture)
    result = splat.render_splat_preview(host, "Splat", "Cam", frame=34, max_size=128)

    assert captured["write_class"] == "Write"
    assert captured["resized_class"] == "Reformat"
    assert captured["render_class"] == "SplatRender"
    assert captured["render_inputs"] == ["Input", "Input"]
    assert captured["resized_values"]["box_width"] == 128
    assert captured["resized_values"]["box_height"] == 128
    preview_module.cleanup_preview(result["preview_id"])


def test_render_requires_native_splat_renderer(host, splat_file):
    splat.import_splat_reader(host, str(splat_file), name="Splat")
    Node(host, "PerspectiveCamera", host.root_node, name="Cam")
    del host.nodes.SplatRender
    with pytest.raises(splat.SplatError) as error:
        splat.render_splat_preview(host, "Splat", "Cam")
    assert error.value.code == "capability_unavailable"
    assert error.value.context["reason"] == "splat_render_class_unavailable"


def test_reader_classes_include_documented_nuke17_importers(host, splat_file):
    assert {"GeoImport", "GeoReference"} <= set(splat.SPLAT_READER_CLASSES)
    assert splat.SPLAT_READER_CLASSES[0] == "SplatReader"
    # _require_reader_node accepts any documented importer class.
    for node_class in ("GeoImport", "GeoReference"):
        node = Node(host, node_class, host.root_node, name=node_class, file="x")
        assert splat._require_reader_node(host, node_class) is node


def test_render_short_range_and_owned_files(host, splat_file):
    splat.import_splat_reader(host, str(splat_file), name="Splat")
    Node(host, "PerspectiveCamera", host.root_node, name="Cam")
    result = splat.render_splat_preview(host, "Splat", "Cam", frame_range=[3, 5])
    assert result["frames"] == [3, 4, 5]
    assert [entry["frame"] for entry in result["files"]] == [3, 4, 5]
    assert all(Path(entry["file_path"]).is_file() for entry in result["files"])
    preview_module.cleanup_preview(result["preview_id"])


def test_render_rejects_camera_missing_or_bad_range(host, splat_file):
    splat.import_splat_reader(host, str(splat_file), name="Splat")
    Node(host, "PerspectiveCamera", host.root_node, name="Cam")
    with pytest.raises(splat.SplatError, match="camera"):
        splat.render_splat_preview(host, "Splat", "NoCam")
    with pytest.raises(splat.SplatError, match="frame_range"):
        splat.render_splat_preview(host, "Splat", "Cam", frame_range=[1, 20])


def test_skill_entrypoints_return_structured_errors(monkeypatch, host, splat_file):
    def load(name):
        path = SKILL_ROOT / "scripts" / name
        spec = importlib.util.spec_from_file_location(name.replace(".py", ""), path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    import_module = load("import_splat.py")
    missing = import_module.main.__wrapped__(str(splat_file / "sub"))
    assert missing["success"] is False and missing["error"] == "invalid_request"

    import_module.main.__wrapped__(str(splat_file), name="Splat")
    render = load("render_splat_preview.py").main.__wrapped__
    no_camera = render("Splat", "NoCam")
    assert no_camera["success"] is False and no_camera["error"] == "invalid_request"
