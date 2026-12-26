rows = [[2, 0], [0, 3]]
profile = [2, 1]
for row in rows:
    score = sum(a * b for a, b in zip(row, profile, strict=True))
    print(score)
