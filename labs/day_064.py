from math import exp, log1p
beta = 0.5
reference_gap = 0
for chosen, rejected in [(-3, -3), (-2, -4)]:
    delta = chosen - rejected - reference_gap
    print(round(log1p(exp(-beta * delta)), 3))
