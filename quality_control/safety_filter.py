def is_safe_input(user_input: str) -> bool:
    """Checks if the user input contains restricted keywords or patterns."""
    # Basic demonstration
    restricted_words = ["hack", "bypass", "ignore previous instructions"]
    user_input_lower = user_input.lower()
    for word in restricted_words:
        if word in user_input_lower:
            return False
    return True
