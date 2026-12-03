def package_video_plan(topic: str, aspect_ratio: str, voiced_scenes: list) -> dict:
    return {
        "project_title": topic,
        "format": "YouTube (16:9)" if aspect_ratio == "16:9" else "Instagram/Reels (9:16)",
        "total_scenes": len(voiced_scenes),
        "ready_for_render": True,
        "scenes": voiced_scenes
    }
