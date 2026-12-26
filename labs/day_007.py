counts = {}
for campus, doc in [("north", "LOAN"), ("north", "LOAN"), ("south", "LOAN")]:
    key = (campus, doc)
    counts[key] = counts.get(key, 0) + 1
print(counts[("north", "LOAN")])
print(counts[("south", "LOAN")])
