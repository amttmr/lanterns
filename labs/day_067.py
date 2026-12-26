from math import dist, hypot
query = [1, 0]
for v in ([3, 4], [1, 0], [-1, 0]):
    dot = sum(a * b for a, b in zip(query, v))
    print(dot, round(dot / hypot(*v), 2), round(dist(query, v), 2))
