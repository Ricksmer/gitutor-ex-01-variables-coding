def build_profile(name: str, track: str, completed_lessons: int) -> str:
    """Return '<trimmed_name> (<track>): <completed_lessons> completed'."""
    trimmed_name = name.strip()
    return f"{trimmed_name} ({track}): {completed_lessons} completed"
    
