from math import exp, sqrt
query, keys, values = 1, [0, 1], [2, 6]
scores = [query * key / sqrt(1) for key in keys]
weights = [exp(s - max(scores)) for s in scores]
total = sum(weights)
print([round(w / total, 2) for w in weights])
print(round(sum(w * v for w, v in zip(weights, values)) / total, 2))
