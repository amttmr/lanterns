from math import exp
weight = 0.0
for step in range(3):
    probability = 1 / (1 + exp(-weight))
    print(round(probability, 3))
    weight -= 0.5 * (probability - 1)
