from collections import Counter
labels = ["hours", "devices", "", "hours"]
counts = Counter(x for x in labels if x)
print(sorted(counts.items()))
print("missing", labels.count(""))
