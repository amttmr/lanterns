offered = {"sampling": False, "elicitation": False, "roots": False}
for name in ["sampling", "elicitation", "roots", "unknown"]:
    print(name, "review" if offered.get(name) else "decline")
