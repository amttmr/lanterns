from math import log2
def dcg(grades):
    return sum((2**g - 1) / log2(i + 1) for i, g in enumerate(grades, 1))

grades = [0, 2, 1]
first = next(i for i, g in enumerate(grades, 1) if g)
print(1 / first)
print(round(dcg(grades) / dcg([2, 1, 0]), 3))
