from math import exp, log
counts = {"21": 3, "14": 1, "7": 0}
total = sum(counts.values()) + len(counts)
prob = {k: (v + 1) / total for k, v in counts.items()}
print(max(prob, key=prob.get))
print(round(exp(-log(prob["21"])), 2))
