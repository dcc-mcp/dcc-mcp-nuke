from dcc_mcp_core.skill import skill_entry, skill_error, skill_success

from dcc_mcp_nuke.splat import SplatError, inspect_splat


@skill_entry
def main(node_name, **_kwargs):
    import nuke

    try:
        result = inspect_splat(nuke, node_name)
    except SplatError as exc:
        return skill_error(str(exc), exc.code, **exc.context)
    return skill_success("Inspected Nuke splat reader node", **result)
