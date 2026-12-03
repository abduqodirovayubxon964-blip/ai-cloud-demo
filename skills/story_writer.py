def build_story(topic: str, duration_minutes: int = 12) -> dict:
    scene_count = max(6, min(15, duration_minutes))
    scenes = []
    for i in range(1, scene_count + 1):
        scenes.append({
            "scene_number": i,
            "role": "Hikoyachi" if i % 2 == 1 else "Qahramon",
            "narration": f"{topic} mavzusidagi {i}-sahna matni. Voqealar rivoji davom etmoqda."
        })
    return {
        "topic": topic,
        "duration_minutes": duration_minutes,
        "roles": ["Hikoyachi", "Qahramon"],
        "scenes": scenes
    }
