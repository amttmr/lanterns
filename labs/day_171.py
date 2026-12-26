from math import ceil
qps, mean_s, target = 12, 1.5, 0.75
print(qps * mean_s)
print(ceil(qps * mean_s / target))
print(qps * 160)
