def length(question):
    if not question.strip():
        raise ValueError("empty")
    return len(question)

for i, text in enumerate(["Books?", "", "Hours?"]):
    try:
        print(i, length(text))
    except ValueError:
        print(i, "invalid")
