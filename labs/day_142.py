from math import sqrt
for window in ([0, 0, 0, 0], [3, -3, 3, -3]):
    rms = sqrt(sum(x*x for x in window) / len(window))
    print(rms, rms > 1)
