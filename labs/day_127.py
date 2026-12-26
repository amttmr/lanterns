import re
text = "Ask ana@example.invalid about books"
pattern = r"[\w.+-]+@[\w.-]+\.[A-Za-z]+"
safe = re.sub(pattern, "[email]", text)
print(safe)
print("ana@" in safe)
