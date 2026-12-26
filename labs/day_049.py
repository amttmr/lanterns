tokens = ["books", "are", "due", "<end>"]
inputs, targets = tokens[:-1], tokens[1:]
for i, target in enumerate(targets):
    print(" ".join(inputs[:i + 1]), "->", target)
