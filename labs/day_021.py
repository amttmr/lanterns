def rule(question):
    words = set(question.casefold().rstrip("?").split())
    if "laptop" in words:
        return "devices"
    if "due" in words:
        return "loans"
    return "other"

print(rule("When is my laptop due?"), rule("Books due?"))
