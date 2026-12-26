from math import log
truth = [0, 2]
rows = [[0.7, 0.1, 0.1, 0.1], [0.2, 0.1, 0.5, 0.2]]
losses = [-log(row[y]) for row, y in zip(rows, truth)]
print(round(sum(losses) / len(losses), 3))
