from math import log
counts = {"loans": 5, "devices": 1}
scores = {}
for label, due_count in counts.items():
    likelihood = (due_count + 1) / (10 + 2)
    scores[label] = log(0.5) + log(likelihood)
print(max(scores, key=scores.get))
