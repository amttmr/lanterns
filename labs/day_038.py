from math import sqrt
points = [(1, 1), (2, 2), (3, 3)]
for x, y in points:
    position = ((x - 2) + (y - 2)) / sqrt(2)
    print(round(position, 3))
