from math import exp, log
for score in [-2, 0, 2]:
    p = 1 / (1 + exp(-score))
    loss = -log(p)
    print(round(p, 3), round(loss, 3))
