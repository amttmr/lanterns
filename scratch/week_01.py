# Week 01 memory exercise. Write the Python below these comments.
# 1. Print Lantern's two greeting lines.
# 2. Rebuild preview(question) without importing it. Keep the 500-character limit.
# 3. Call it with spaces, a real library question, and an empty string.
# 4. After a warning, try another valid question. Show each returned message.

def preview(question: str) -> str :
    """Return a message for one library question without printing it."""
    clean = question.strip()
    if clean == "":
        return "Please enter a question."
    if len(clean) > 500:
        return "Please enter a question of 500 characters or fewer."
    return "Ready | " + clean

print("Welcome to Lantern")
print("Ask a library question.")
print(preview("    "))
print(preview("  When does the library open?  "))
print(preview(""))
print(preview("a" * 501))
print(preview("Can I borrow a laptop?"))
