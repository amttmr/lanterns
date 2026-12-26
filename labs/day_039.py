from statistics import mean
points = [1, 2, 8, 9]
centers = [0, 10]
groups = {c: [] for c in centers}
for x in points:
    nearest = min(centers, key=lambda c: abs(x - c))
    groups[nearest].append(x)
print([mean(groups[c]) for c in centers])
