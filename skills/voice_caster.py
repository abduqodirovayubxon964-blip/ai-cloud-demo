ROLE_VOICES = {
    "Hikoyachi": "uz-UZ-SardorNeural",
    "Qahramon": "uz-UZ-MadinaNeural",
}

def assign_voices(visual_scenes: list) -> list:
    voiced_scenes = []
    for item in visual_scenes:
        role = item.get("role", "Hikoyachi")
        voice = ROLE_VOICES.get(role, "uz-UZ-SardorNeural")
        voiced_scenes.append({
            **item,
            "voice": voice
        })
    return voiced_scenes
