from dcc_mcp_core.skill import skill_entry, skill_success

from dcc_mcp_nuke.splat import probe_splat_capability


@skill_entry
def main(**_kwargs):
    import nuke

    return skill_success("Probed Nuke Gaussian splat capability", **probe_splat_capability(nuke))
