from dcc_mcp_core.skill import skill_entry, skill_error, skill_success

from dcc_mcp_nuke.splat import SplatError, import_splat_reader


@skill_entry
def main(splat_path, name=None, settings=None, **_kwargs):
    import nuke

    try:
        result = import_splat_reader(nuke, splat_path, name=name, settings=settings)
    except SplatError as exc:
        return skill_error(str(exc), exc.code, **exc.context)
    return skill_success("Created Nuke splat reader node", **result)
