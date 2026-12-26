states = [[2, 0], [0, 4], [100, 100]]
mask = [1, 1, 0]
kept = [row for row, m in zip(states, mask) if m]
pooled = [sum(col) / len(kept) for col in zip(*kept)]
print(pooled)
