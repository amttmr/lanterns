from math import exp, log
scores = [1002, 1001, 1000, 1000]
weights = [exp(s - max(scores)) for s in scores]
probs = [w / sum(weights) for w in weights]
print([round(p, 3) for p in probs])
print(round(-log(probs[0]), 3))
