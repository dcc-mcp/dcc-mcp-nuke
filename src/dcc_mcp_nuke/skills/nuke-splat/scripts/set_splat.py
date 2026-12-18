from dcc_mcp_core.skill import skill_entry, skill_error, skill_success

from dcc_mcp_nuke.splat import SplatError, set_splat_file


@skill_entry
def main(node_name, splat_path, **_kwargs):
    import nuke

    try:
        result = set_splat_file(nuke, node_name, splat_path)
    except SplatError as exc:
        return skill_error(str(exc), exc.code, **exc.context)
    return skill_success("Updated Nuke splat reader path", **result)
