def build_scenes_visuals(story_data: dict, aspect_ratio: str = "16:9") -> list:
    visual_scenes = []
    for scene in story_data.get("scenes", []):
        idx = scene["scene_number"]
        role = scene["role"]
        visual_scenes.append({
            "scene_number": idx,
            "role": role,
            "character_spec": f"{role} — ifodali yuz, zamonaviy animatsion uslub, harakatdagi holat",
            "environment_spec": "Kechki yorug'lik, chuqur atmosfera, yuqori sifatli 2D/3D animatsiya muhiti",
            "aspect_ratio": aspect_ratio,
            "narration": scene["narration"]
        })
    return visual_scenes
