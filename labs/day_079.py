scores = {}
for ranking in [["DEVICE", "LOAN"], ["LOAN", "HOURS"]]:
    for rank, key in enumerate(ranking, 1):
        scores[key] = scores.get(key, 0) + 1 / (60 + rank)
print(sorted(scores, key=scores.get, reverse=True))
