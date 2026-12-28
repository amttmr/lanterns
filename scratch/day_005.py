def preview(question):
    clean = question.strip()
    if clean == "":
        return "Please enter a question."
    return "Ready | " + clean

print(preview("  Books due? "))
print(preview(" "))
