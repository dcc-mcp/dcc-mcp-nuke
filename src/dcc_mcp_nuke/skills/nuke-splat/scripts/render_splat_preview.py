from dcc_mcp_core.skill import skill_entry, skill_error, skill_success

from dcc_mcp_nuke.splat import SplatError, render_splat_preview


@skill_entry
def main(node_name, camera_name, frame=None, frame_range=None, max_size=512, **_kwargs):
    import nuke

    try:
        result = render_splat_preview(
            nuke, node_name, camera_name, frame=frame, frame_range=frame_range, max_size=max_size
        )
    except SplatError as exc:
        return skill_error(str(exc), exc.code, **exc.context)
    return skill_success("Rendered Nuke splat preview", **result)
