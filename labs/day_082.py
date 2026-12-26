remaining = 45
chosen = []
for doc, size in [("LOAN", 30), ("HOURS", 20), ("DEVICE", 15)]:
    if size <= remaining:
        chosen.append(doc)
        remaining -= size
print(chosen, remaining)
