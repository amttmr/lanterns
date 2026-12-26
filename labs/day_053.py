values = [2, 4, 12]
for i, original in enumerate(values):
    allowed = values[:i + 1]
    update = sum(allowed) / len(allowed)
    print(original + update)
