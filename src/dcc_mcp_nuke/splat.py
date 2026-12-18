"""Bounded Gaussian splat import, inspection, and camera preview for Nuke.

Nuke exposes Gaussian splat nodes as a native 3D feature in newer releases. This
module never assumes the feature exists: every tool probes the host at call time
and returns ``capability_unavailable`` when the reader class is missing or the
reported version predates native splat support. The probe is non-mutating.

Rendering reuses the temporary-graph, frame/proxy/selection restoration and
owned file-reference conventions from :mod:`dcc_mcp_nuke.preview`; splat previews
live in the same registry and are released with ``cleanup_preview``.
"""

from __future__ import annotations

import math
import os
import re
import uuid
from pathlib import Path
from typing import Any

from dcc_mcp_nuke import preview as preview_module
from dcc_mcp_nuke.host_flavor import detect_host_flavor
from dcc_mcp_nuke.node_graph import _graph_snapshot, create_node_handle, delete_node_handle

#: Candidate native reader classes. The first one present on ``nuke.nodes`` wins.
#: ``SplatReader``/``GaussianSplatReader`` are kept first for existing hosts;
#: ``GeoImport``/``GeoReference`` are the documented Nuke 17 importers and are
#: appended so a host exposing only those is still discovered and accepted.
SPLAT_READER_CLASSES: tuple[str, ...] = (
    "SplatReader",
    "GaussianSplatReader",
    "GeoImport",
    "GeoReference",
)

#: Generic importers that predate native splat support. They only read splats
#: starting in Nuke 17, so discovering one of them is not itself a splat
#: capability signal on older hosts.
GEO_IMPORTER_CLASSES: frozenset[str] = frozenset({"GeoImport", "GeoReference"})

#: Lowest Nuke major/minor with native splat support for the dedicated readers.
#: A host that exposes a reader but does not report a version is still allowed:
#: class presence is authoritative when no version string is available.
MIN_SPLAT_VERSION: tuple[int, int] = (15, 0)
#: The generic Geo importers gained splat support only in Nuke 17.
MIN_GEO_SPLAT_VERSION: tuple[int, int] = (17, 0)

#: Native renderer that rasterizes splat geometry into a 2D image for Write.
SPLAT_RENDER_CLASS = "SplatRender"

#: Write-node file knob (unrelated to the reader-specific knobs below).
SPLAT_FILE_KNOB = "file"
#: Documented path knob for each reader class; all others use ``file``.
_READER_FILE_KNOBS: dict[str, str] = {"GeoReference": "file_path"}


def _file_knob(reader_class: str) -> str:
    """Resolve the file knob a reader class actually exposes."""
    return _READER_FILE_KNOBS.get(reader_class, SPLAT_FILE_KNOB)


_SPLAT_SETTINGS: dict[str, tuple[str, Any]] = {
    "point_size": ("pointSize", (float, int)),
    "max_points": ("maxPoints", (int,)),
}
_ALLOWED_SUFFIXES = frozenset({".ply", ".splat", ".ksplat"})
_IDENTIFIER = re.compile(r"^[A-Za-z_][A-Za-z0-9_]{0,63}$")
_VERSION = re.compile(r"^(\d+)\.(\d+)")
MAX_PREVIEW_FRAMES = 8


class SplatError(ValueError):
    """An actionable splat capability, validation, or host failure."""

    def __init__(self, message: str, code: str = "invalid_request", **context: Any) -> None:
        super().__init__(message)
        self.code = code
        self.context = context


def _is_link(path: Path) -> bool:
    try:
        return path.is_symlink() or bool(getattr(path.lstat(), "st_file_attributes", 0) & 0x400)
    except OSError:
        # A missing component raises FileNotFoundError, but a non-directory parent
        # (e.g. "scan.ply/sub") raises NotADirectoryError on POSIX. Neither can be a
        # symlink; downstream file validation rejects the path as an invalid request.
        return False


def _host_version(nuke: Any) -> str:
    raw = getattr(nuke, "NUKE_VERSION_STRING", "")
    if not raw:
        env = getattr(nuke, "env", None)
        getter = getattr(env, "get", None)
        if callable(getter):
            raw = getter("NukeVersionString", "") or getter("NukeVersion", "")
    return str(raw or "")


def _version_tuple(raw: str) -> tuple[int, int] | None:
    match = _VERSION.match(raw)
    return (int(match.group(1)), int(match.group(2))) if match else None


def _reader_class(nuke: Any) -> str | None:
    """Probe ``nuke.nodes`` without creating a node or starting a render."""
    namespace = getattr(nuke, "nodes", None)
    for candidate in SPLAT_READER_CLASSES:
        if callable(getattr(namespace, candidate, None)):
            return candidate
    return None


def probe_splat_capability(nuke: Any) -> dict[str, Any]:
    """Return a non-authorizing report of native splat support in this host."""
    version_text = _host_version(nuke)
    version = _version_tuple(version_text)
    reader = _reader_class(nuke)
    # Generic Geo importers predate native splat support: discovering one on a
    # pre-17 host is not evidence of splat capability, so they require 17.0+.
    required = MIN_GEO_SPLAT_VERSION if reader in GEO_IMPORTER_CLASSES else MIN_SPLAT_VERSION
    reason = None
    if reader is None:
        reason = "splat_reader_class_unavailable"
    elif version is not None and version < required:
        reason = "host_version_below_minimum"
    return {
        "available": reason is None,
        "reason": reason,
        "reader_class": reader,
        "host_version": version_text or "unknown",
        "host_flavor": detect_host_flavor(nuke).flavor,
        "minimum_version": list(MIN_SPLAT_VERSION),
        "effective_minimum_version": list(required),
        "candidate_classes": list(SPLAT_READER_CLASSES),
        "probe": "nuke.nodes class presence + per-class version gate; no node created and no render started",
    }


def _require_capability(nuke: Any) -> dict[str, Any]:
    report = probe_splat_capability(nuke)
    if not report["available"]:
        raise SplatError(
            "Gaussian splat support is unavailable in this Nuke host",
            "capability_unavailable",
            reason=report["reason"],
            reader_class=report["reader_class"],
            host_version=report["host_version"],
            host_flavor=report["host_flavor"],
            minimum_version=report["minimum_version"],
            effective_minimum_version=report["effective_minimum_version"],
            candidate_classes=report["candidate_classes"],
        )
    return report


def _input_file(value: Any) -> Path:
    if (
        not isinstance(value, str)
        or not value
        or len(value) > 8192
        or any(ord(char) < 32 or char in "[]$" for char in value)
    ):
        raise SplatError("splat_path must be an absolute local file path")
    path = Path(value).expanduser()
    if not path.is_absolute() or str(value).startswith(("//", "\\\\")):
        raise SplatError("splat_path must be an absolute local file path")
    if any(part in {".", ".."} for part in path.parts) or any(_is_link(item) for item in (path, *path.parents)):
        raise SplatError("splat_path must not traverse symlinks or relative components")
    if path.suffix.lower() not in _ALLOWED_SUFFIXES:
        raise SplatError("splat_path must use a supported splat file suffix")
    if not path.is_file() or path.stat().st_size <= 0:
        raise SplatError("splat_path must be an existing nonempty file")
    return path.resolve()


def _knob_value(knob: Any) -> Any:
    for method in ("value", "getValue"):
        reader = getattr(knob, method, None)
        if callable(reader):
            return reader()
    return getattr(knob, "current", None)


def _set_value(node: Any, knob_name: str, value: Any) -> Any:
    knobs = node.knobs()
    if knob_name not in knobs:
        raise SplatError(
            "required splat knob is unavailable", "capability_unavailable", reader_class=node.Class(), knob=knob_name
        )
    knob = knobs[knob_name]
    knob.setValue(value)
    actual = _knob_value(knob)
    if actual != value:
        raise SplatError("splat knob readback differs from request", "host_error", knob=knob_name)
    return actual


def _settings(settings: Any) -> dict[str, Any]:
    if settings is None:
        return {}
    if not isinstance(settings, dict) or set(settings) - set(_SPLAT_SETTINGS):
        raise SplatError("settings contain an unsupported splat knob")
    result = {}
    for name, value in settings.items():
        knob_name, types = _SPLAT_SETTINGS[name]
        if not isinstance(value, types) or isinstance(value, bool) or not math.isfinite(float(value)):
            raise SplatError(f"{name} must be a finite number")
        if knob_name == "maxPoints":
            if type(value) is not int or not 1 <= value <= 100_000_000:
                raise SplatError("max_points must be an integer from 1 through 100000000")
        elif not 0.001 <= float(value) <= 1000:
            raise SplatError("point_size must be between 0.001 and 1000")
        result[knob_name] = value
    return result


def _unique_name(nuke: Any, prefix: str) -> str:
    candidate = prefix
    for index in range(1001):
        if nuke.toNode(candidate) is None:
            return candidate
        candidate = f"{prefix}{index + 1}"
    raise SplatError("splat node name collision limit exceeded")


def _restore_selection(nuke: Any, previous: list[tuple[Any, bool]]) -> None:
    for node in nuke.allNodes(recurseGroups=True):
        node.setSelected(False)
    for node, selected in previous:
        node.setSelected(selected)


def import_splat_reader(
    nuke: Any,
    splat_path: str,
    *,
    name: str | None = None,
    settings: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Create one configured SplatReader node without clearing the graph."""
    capability = _require_capability(nuke)
    path = _input_file(splat_path)
    values = _settings(settings)
    if name is not None and (not isinstance(name, str) or not _IDENTIFIER.fullmatch(name)):
        raise SplatError("name must be a simple node identifier of at most 64 characters")

    root = nuke.root()
    with root:
        before = _graph_snapshot(nuke)
        previous = [(node, node.isSelected()) for node in before.values()]
        modified = root.modified()
        if type(modified) is not bool:
            raise SplatError("Root modified state is unavailable", "host_error")
        created = None
        try:
            for node, _selected in previous:
                node.setSelected(False)
            try:
                created = create_node_handle(
                    nuke, capability["reader_class"], name=_unique_name(nuke, name or "SplatReader")
                )
            except ValueError as exc:
                if "not available" in str(exc):
                    raise SplatError(
                        "Splat reader node could not be created",
                        "capability_unavailable",
                        reader_class=capability["reader_class"],
                    ) from None
                raise
            file_knob = _file_knob(capability["reader_class"])
            applied: dict[str, Any] = {file_knob: _set_value(created, file_knob, path.as_posix())}
            ignored: list[str] = []
            for knob_name, value in values.items():
                if knob_name in created.knobs():
                    applied[knob_name] = _set_value(created, knob_name, value)
                else:
                    ignored.append(knob_name)
            after = _graph_snapshot(nuke)
            if any(identity not in after for identity in before) or len(after) != len(before) + 1:
                raise SplatError("splat import changed the graph outside its requested node", "host_error")
            _restore_selection(nuke, previous)
            return {
                "node": created.fullName(),
                "node_class": created.Class(),
                "splat_path": path.as_posix(),
                "applied_knobs": applied,
                "ignored_knobs": ignored,
                "host_flavor": capability["host_flavor"],
            }
        except BaseException:
            try:
                if created is not None:
                    delete_node_handle(nuke, created)
                _restore_selection(nuke, previous)
                root.setModified(modified)
                if _graph_snapshot(nuke) != before or root.modified() != modified:
                    raise RuntimeError
            except Exception:
                raise SplatError("splat import failed and rollback could not be verified", "rollback_failed") from None
            raise


def _require_reader_node(nuke: Any, node_name: Any) -> Any:
    if not isinstance(node_name, str) or not node_name or len(node_name) > 512:
        raise SplatError("node_name must identify an existing splat reader node")
    node = nuke.toNode(node_name)
    if node is None or node.fullName() != node_name or node.Class() not in SPLAT_READER_CLASSES:
        raise SplatError("node_name must identify an existing splat reader node")
    return node


def inspect_splat(nuke: Any, node_name: str) -> dict[str, Any]:
    """Read back bounded splat metadata without editing the graph."""
    capability = _require_capability(nuke)
    node = _require_reader_node(nuke, node_name)
    knobs = node.knobs()
    file_knob = _file_knob(node.Class())
    file_value = _knob_value(knobs[file_knob]) if file_knob in knobs else None
    point_count = _knob_value(knobs["pointCount"]) if "pointCount" in knobs else None
    transform_reader = getattr(node, "getTransform", None)
    transform = transform_reader() if callable(transform_reader) else None
    if transform is not None and not isinstance(transform, (str, int, float, bool, list, dict)):
        transform = str(transform)
    return {
        "node": node.fullName(),
        "node_class": node.Class(),
        "splat_path": file_value,
        "point_count": point_count,
        "point_count_available": point_count is not None,
        "transform": transform,
        "transform_available": transform is not None,
        "host_flavor": capability["host_flavor"],
        "read_only": True,
    }


def set_splat_file(nuke: Any, node_name: str, splat_path: str) -> dict[str, Any]:
    """Point an existing splat reader at a validated file, with readback."""
    _require_capability(nuke)
    node = _require_reader_node(nuke, node_name)
    path = _input_file(splat_path)
    value = _set_value(node, _file_knob(node.Class()), path.as_posix())
    return {
        "node": node.fullName(),
        "node_class": node.Class(),
        "splat_path": value,
        "readback_verified": True,
    }


def _require_camera(nuke: Any, camera_name: Any) -> Any:
    if not isinstance(camera_name, str) or not camera_name or len(camera_name) > 512:
        raise SplatError("camera_name must identify an existing camera node")
    node = nuke.toNode(camera_name)
    if node is None or node.fullName() != camera_name or "camera" not in str(node.Class()).lower():
        raise SplatError("camera_name must identify an existing camera node")
    return node


def _require_splat_render(nuke: Any) -> None:
    """Preview needs a native rasterizer; do not report success with a Scene->Write graph."""
    renderer = getattr(getattr(nuke, "nodes", None), SPLAT_RENDER_CLASS, None)
    if not callable(renderer):
        raise SplatError(
            "native splat renderer is unavailable for camera preview",
            "capability_unavailable",
            reason="splat_render_class_unavailable",
            renderer_class=SPLAT_RENDER_CLASS,
        )


def _frames(nuke: Any, frame: Any, frame_range: Any) -> list[int]:
    if frame_range is not None:
        if (
            not isinstance(frame_range, list)
            or len(frame_range) != 2
            or any(type(value) is not int for value in frame_range)
        ):
            raise SplatError("frame_range must be [first, last] with two integers")
        first, last = frame_range
        if first > last or last - first + 1 > MAX_PREVIEW_FRAMES:
            raise SplatError(f"frame_range must cover between 1 and {MAX_PREVIEW_FRAMES} frames")
        return list(range(first, last + 1))
    if frame is None:
        return [int(nuke.frame())]
    if type(frame) is not int:
        raise SplatError("frame must be an integer")
    return [frame]


def render_splat_preview(
    nuke: Any,
    node_name: str,
    camera_name: str,
    *,
    frame: int | None = None,
    frame_range: list[int] | None = None,
    max_size: int = 512,
) -> dict[str, Any]:
    """Render a bounded splat preview through an explicit camera into owned PNGs."""
    capability = _require_capability(nuke)
    _require_splat_render(nuke)
    source = _require_reader_node(nuke, node_name)
    camera = _require_camera(nuke, camera_name)
    frames = _frames(nuke, frame, frame_range)
    if type(max_size) is not int or not 16 <= max_size <= 1024:
        raise SplatError("max_size must be between 16 and 1024")
    if len(preview_module._PREVIEWS) >= preview_module.MAX_PREVIEWS:
        raise SplatError("preview limit reached; call cleanup_preview before rendering another preview")

    preview_id = uuid.uuid4().hex
    directory = preview_module.tempfile.TemporaryDirectory(prefix="dcc-mcp-nuke-preview-")
    owned_root = Path(directory.name).resolve()
    files = []
    try:
        with preview_module._temporary_graph(nuke, source, preview_id) as group:
            with group:
                splat_input = nuke.nodes.Input()
                camera_input = nuke.nodes.Input()
                # SplatRender performs the camera-to-pixel rasterization; a bare
                # Scene->Write graph cannot produce a splat preview image.
                render = nuke.nodes.SplatRender()
                render.setInput(0, splat_input)
                render.setInput(1, camera_input)
                # Bound the output before Write (the project format may be HD) so
                # max_size constrains dimensions, not merely post-render validation.
                resized = nuke.nodes.Reformat(
                    type="to box",
                    box_width=max_size,
                    box_height=max_size,
                    box_fixed=True,
                    box_pixel_aspect=1.0,
                    resize="distort",
                    pbb=False,
                )
                resized.setInput(0, render)
                write = nuke.nodes.Write(file="", file_type="png", channels="rgb", raw=True)
                write.setInput(0, resized)
            if not group.setInput(0, source) or group.input(0) != source:
                raise SplatError("splat preview input could not be connected", "host_error")
            if not group.setInput(1, camera) or group.input(1) != camera:
                raise SplatError("splat preview camera could not be connected", "host_error")
            for value in frames:
                nuke.frame(value)
                path = owned_root / f"preview_{value:04d}.png"
                if owned_root not in path.resolve().parents:
                    raise SplatError("preview output path escaped its owned directory")
                write[SPLAT_FILE_KNOB].setValue(path.as_posix())
                nuke.execute(write, value, value, 1)
                image_info = preview_module._inspect_png(path, max_size)
                files.append(
                    {
                        "frame": value,
                        "file_path": str(path),
                        "file_ref": {"uri": path.as_uri(), "mime_type": "image/png", **image_info},
                    }
                )
        preview_module._PREVIEWS[preview_id] = directory
        return {
            "node": source.fullName(),
            "camera": camera.fullName(),
            "frames": frames,
            "max_size": max_size,
            "encoding": "RGB PNG; temporary owned files, released by cleanup_preview",
            "host_flavor": capability["host_flavor"],
            "preview_id": preview_id,
            "owner_pid": os.getpid(),
            "lifetime": "until cleanup_preview or normal host exit",
            "files": files,
        }
    except BaseException:
        directory.cleanup()
        raise
