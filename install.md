# Install dcc-mcp-nuke

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/dcc-buddy-nuke-icon-dark.svg">
  <img align="right" src="docs/assets/dcc-buddy-nuke-icon.svg" width="32" height="32" alt="">
</picture>

This runbook installs, verifies, upgrades, and removes the DCC Buddy adapter for
Foundry Nuke. The adapter follows the
[DCC Buddy Adapter Install SOP v1](https://dcc-mcp.github.io/dcc-mcp-core/guide/adapter-install-sop).

## Requirements

- **Nuke:** Nuke, NukeX, or Nuke Studio 14.0 or newer.
- **Python:** the interpreter that matches the selected Nuke installation; an
  unrelated system Python cannot make the package importable inside Nuke.
- **dcc-mcp-core:** `>=0.22.2,<0.23.0` in that same interpreter. Core 0.22 owns
  the adapter Install SOP schema and deployment API, and moved the default
  registry to `~/.dcc-mcp/registry-live` so Nuke stays visible to a 0.22
  gateway and CLI. The upper bound is deliberate: it must match the pin in
  `pyproject.toml`, so an untested Core minor fails at dependency resolution
  instead of at import inside a user's Nuke.
- **Platforms:** Windows, macOS, and Linux. Nuke's own qualified operating
  systems and licensing requirements still apply.
- **Permissions:** write access to the selected Nuke plug-in profile, normally
  `%USERPROFILE%\.nuke` on Windows and `$HOME/.nuke` on macOS/Linux.

Install the wheel with the exact target interpreter before running the
lifecycle command:

```text
<nuke-python> -m pip install --upgrade "dcc-mcp-nuke"
```

On macOS, Foundry ships Nuke's Python application inside the Nuke app bundle.
On Windows and Linux, pass the exact compatible interpreter configured for the
Nuke installation. Do not fall back to whichever `python` happens to be on
`PATH`.

## Supported versions

| Nuke | Embedded Python line | Adapter | dcc-mcp-core | Platforms |
|---|---|---|---|---|
| Nuke 14.x | Python 3.9 | 0.14.1+ | 0.22.2+ | Windows/macOS/Linux |
| Nuke 15.x | Python 3.10 | 0.14.1+ | 0.22.2+ | Windows/macOS/Linux |
| Nuke 16.x | Python 3.11 | 0.14.1+ | 0.22.2+ | Windows/macOS/Linux |
| Nuke 17.0 / 17.1 | Python 3.11 | 0.14.1+ | 0.22.2+ | Windows/macOS/Linux |

Foundry documents Python 3.11.11 for
[Nuke 17.0](https://learn.foundry.com/nuke/17.0v2/content/comp_environment/script_editor/nuke_python_module.html)
and [Nuke 17.1](https://learn.foundry.com/nuke/17.1/content/comp_environment/script_editor/nuke_python_module.html).
The package's broader Python support and CI matrix do not determine Nuke's
embedded interpreter version.

The installer checks the selected Nuke version, target interpreter, adapter
version, Core floor, `NUKE_PATH`, profile, existing receipt, and partial state
before writing anything. A Python major/minor mismatch fails closed.

## Nuke, NukeX, and Nuke Studio

All three entry points share one installation, one embedded Python
interpreter, and one `~/.nuke` plug-in profile, so install once. Point
`--dcc-path` at whichever executable you want the installer to preflight; the
managed block it writes calls `nuke.pluginAddPath()` once and is picked up by
`Nuke`, `NukeX`, and `Nuke Studio` alike. The receipt stays a single
`dcc_type=nuke` entry, and the shared `init.py` still holds exactly one
managed block.

Install `dccmcp` separately using the [CLI instructions](README.md#install-or-update-the-cli);
the adapter wheel does not provide it. Confirm which entry point the adapter
detected after install:

```text
dccmcp call nuke_diagnostics__host_flavor --dcc-type nuke --json '{}'
```

Studio-only skills such as `nuke-studio-timeline` are gated on the
`nukestudio` host flavor. On a plain Nuke or NukeX session they stay
discoverable but refuse to load with an explicit `capability_unavailable`
error. The README documents the full flavor and capability table.

### Standalone Hiero and HieroPlayer are out of scope

Standalone Hiero and HieroPlayer processes are a separate product family. They
resolve their own plug-in profile rather than `~/.nuke` and are not expected to
provide the `nuke` module this adapter's managed block imports, so they are
**not** covered by this package. Installing into them is unsupported, and this
repository does not ship a second adapter for them.

Revisit a separate package only if all of the following become true:

- A supported Foundry release ships Hiero or HieroPlayer without the `nuke`
  module that the managed block depends on.
- Foundry documents a profile other than `~/.nuke` as the only supported
  plug-in path for those processes.
- A supported workflow requires timeline, conform, or project-bin control from
  a standalone Hiero process rather than from Nuke Studio.

## Agent quick path

Planning is the default and does not mutate the profile:

```text
dcc-mcp-nuke install --dcc-path <nuke-executable> --python <nuke-python> --json
```

Review the JSON plan and its machine-executable `next_steps`, then execute it:

```text
dcc-mcp-nuke install --dcc-path <nuke-executable> --python <nuke-python> --json --yes
dcc-mcp-nuke status --dcc-path <nuke-executable> --python <nuke-python> --json
```

All verbs accept `--json`, `--yes`, `--dry-run`, `--dcc-path`, and `--python`.
Exit codes are `0` success/plan, `10` preflight, `20` acquisition, `30`
transaction, `40` verify-to-usable, and `50` a proven restart requirement.

## Manual path

The installer creates a dedicated `dcc-mcp-nuke` plug-in directory beneath
the selected Nuke profile and adds one bounded, marked block to the profile's
shared `init.py`. It preserves all user-owned content; it never replaces the
shared file wholesale. The managed block calls `nuke.pluginAddPath()` so Nuke
loads the adapter's own `init.py` and `menu.py`.

If `NUKE_PATH` is unset, the selected profile is the user's `.nuke` directory.
If `NUKE_PATH` is set, its first entry is used and recorded. Set
`DCC_MCP_NUKE_PROFILE` when an operator deliberately needs another exact
profile. Use `--dry-run --json` to inspect the resolved path before execution.

Every mutation stages the complete plug-in directory, preserves the previous
payload and receipt until commit, and rolls back both the plug-in and shared
startup file on failure. A successful transaction writes
`.dcc-mcp/receipts/nuke.json` under the selected profile.

## Verify

### Operator-pinned UI runtime

An operator can supply Core's `UiControlRuntimeOptions` from a trusted Nuke
startup script when a separate, pinned DCC-CUA runtime is needed. This requires
a Core version that provides that class; normal startup retains the documented
minimum Core version.

```python
from dcc_mcp_core.server import UiControlRuntimeOptions
from dcc_mcp_nuke import start_server

start_server(ui_control=UiControlRuntimeOptions(
    binary="/absolute/path/to/dcc-cua",
    sha256="<verified SHA-256 of that executable>",
    runtime_version="<exact runtime version>",
    transport="owned_mcp_pixels",
    observation_mode="pixels_only",
    allowed_actions=("click", "drag", "keypress", "type"),
))
```

The binary identity and action list are operator ceilings. Agent Host task
authorization, exact process/window binding, fresh observations and native
input checks still apply. Core owns this runtime's child process and session;
it does not replace another client's running DCC-CUA host. Runtime options are
not accepted through scene tools or environment JSON. Stop the adapter before
changing a running server's runtime configuration.

Start the selected Nuke GUI, wait for its plug-in startup, then run:

```text
dcc-mcp-nuke verify --dcc-path <nuke-executable> --python <nuke-python> --json
dccmcp wait-ready --dcc-type nuke
dccmcp call nuke_diagnostics__ping --dcc-type nuke --json '{}'
```

Verification checks the receipt, SHA-256 digests, shared `init.py` registration,
target-interpreter imports, bootstrap error log, one live registry entry, and
the read-only main-thread `nuke_diagnostics__ping` tool. A copied plug-in or
healthy transport alone does not produce `directly_usable: true`.

## Upgrade

Save work and close Nuke before replacing loaded adapter files:

```text
<nuke-python> -m pip install --upgrade "dcc-mcp-nuke"
dcc-mcp-nuke upgrade --dcc-path <nuke-executable> --python <nuke-python> --json
dcc-mcp-nuke upgrade --dcc-path <nuke-executable> --python <nuke-python> --json --yes
```

After restarting Nuke, rerun `verify`. If the replacement fails, the previous
receipted payload, managed registration, and receipt are restored.

## Uninstall

Plan first, then remove only files and the exact managed block named by the
receipt:

```text
dcc-mcp-nuke uninstall --dcc-path <nuke-executable> --python <nuke-python> --json
dcc-mcp-nuke uninstall --dcc-path <nuke-executable> --python <nuke-python> --json --yes
<nuke-python> -m pip uninstall dcc-mcp-nuke
```

Uninstall is idempotent. It refuses unreceipted or modified files and preserves
all unrelated content in the shared Nuke `init.py`.

## Troubleshooting

| Result | Meaning | Recovery |
|---|---|---|
| Exit `10`, host | Nuke is missing, ambiguous, or older than 14.0. | Pass the exact executable with `--dcc-path`. |
| Exit `10`, Python | The interpreter is missing, lacks this adapter/Core, or does not match Nuke's embedded Python line. | Install the wheel into the exact target interpreter and pass it with `--python`. |
| Exit `10`, partial | Plug-in files or a managed block exist without trustworthy receipt ownership. | Inspect `status --json`; preserve unknown files and repair ownership deliberately. |
| Exit `30` | Staging, receipt commit, shared-file update, or rollback failed. | Preserve the report and previous receipt; resolve permissions before retrying. |
| Exit `40`, bootstrap | Nuke loaded the hook but captured an import/startup exception. | Inspect `<profile>/.dcc-mcp/logs/*.host-errors.log`, fix the reported target environment, and restart Nuke. |
| Exit `40`, readiness | No unique live Nuke instance answered the typed ping. | Start the selected licensed Nuke GUI, wait for startup, then rerun `verify`. |
| Exit `50` | Core found a loaded/locked adapter artifact. | Save work, close the locking Nuke process, and repeat the exact command. |

The Core catalog handoff should use
`https://raw.githubusercontent.com/dcc-mcp/dcc-mcp-nuke/main/install.md` as the
adapter `instructions_url`.
