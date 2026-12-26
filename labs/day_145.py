from math import sqrt
signal, noise, keep = 2.0, -1.0, 0.64
x = sqrt(keep)*signal + sqrt(1-keep)*noise
estimate = (x - sqrt(1-keep)*noise) / sqrt(keep)
print(round(x, 2), round(estimate, 2))
