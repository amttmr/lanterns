def preview(question: str) -> str:
    """Return a message for one library question without printing it."""
    clean = question.strip()
    if clean == "":
        return "Please enter a question."
    if len(clean) > 500:
        return "Please enter a question of 500 characters or fewer."
    return "Ready | " + clean
