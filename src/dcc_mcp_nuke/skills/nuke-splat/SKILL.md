---
name: nuke-splat
description: >-
  Domain skill - import and inspect Gaussian splat reader nodes and render a
  bounded single-frame or short-frame camera preview in Nuke. Use for .ply,
  .splat or .ksplat scan assets that must be read or previewed like a compositing
  element. Returns capability_unavailable, without creating nodes or false
  success, when the host lacks native splat support. Not for real GPU-final
  rendering, 3D scene authoring or unsupported splat formats.
license: MIT
compatibility: "Nuke with native Gaussian splat support; Python 3.9+; dcc-mcp-core 0.22+"
allowed-tools: Python
metadata:
  dcc-mcp:
    dcc: nuke
    version: "0.0.0"
    layer: domain
    stage: scene
    search-hint: "nuke gaussian splat splatreader import ply splat ksplat point cloud camera render preview 3d scan"
    tags: "nuke, gaussian-splat, splatreader, import, render, preview"
    tools: tools.yaml
---

# Nuke Gaussian splat

Splat support is probed at call time by checking the native reader class on
`nuke.nodes` and the reported host version. Call `probe_splat_capability` first
for a read-only readiness report. Native class presence is authoritative; a
host that exposes the reader is allowed even when it does not report a version.
The dedicated `SplatReader`/`GaussianSplatReader` readers need Nuke 15+, while
the generic `GeoImport`/`GeoReference` importers only read splats on Nuke 17+,
so discovering a generic importer on an older host is not treated as splat
support. Every operation returns `capability_unavailable` when support is
missing and never creates a node or reports a false success.

`import_splat_reader` creates one configured reader node additively. It accepts
only an absolute, local, non-symlink path to an existing nonempty `.ply`,
`.splat` or `.ksplat` file, writes the native file knob and optional bounded
point-size/max-point knobs with readback, resolves name collisions, and restores
selection and dirty state on failure. It does not clear or reorder the graph.
The native reader may be `SplatReader`, `GaussianSplatReader`, or the documented
Nuke 17 `GeoImport`/`GeoReference` importer, whichever the host exposes first.
The file knob is resolved per reader class: `GeoReference` uses the documented
`file_path` knob, all others use `file`.

`inspect_splat` reads back the path plus point-count and transform metadata when
the host exposes them; absent native metadata is reported as unavailable, not
invented. `set_splat_file` repoints one existing reader through the same path
validation and requires a matching readback.

`render_splat_preview` renders one frame or a short range (at most eight frames)
through an explicitly named camera into temporary RGB PNG file references. The
camera-to-pixel conversion uses the native `SplatRender` node (the splat feeds
its scene input, the camera its cam input), followed by a bounded `Reformat` so
`max_size` constrains the PNG dimensions before `Write`; hosts without a native
splat renderer return `capability_unavailable`. It reuses the `nuke-preview`
temporary graph and state-restoration convention: frame, proxy mode, selection,
dirty state, group context and undo recording are restored, and the temporary
graph is removed on success or failure. The output is a bounded inspection
preview, not a final GPU-quality render. Release every returned `preview_id`
with `cleanup_preview`.
