scores = [0.8, 0.8, 0.8, 0.8]
actual = [1, 0, 1, 0]
brier = sum((p - y) ** 2 for p, y in zip(scores, actual)) / len(scores)
print(sum(scores) / len(scores), sum(actual) / len(actual), round(brier, 3))
