from math import ceil
ms = sorted([40]*18 + [90, 800])
print(ms[ceil(.95*len(ms))-1], max(ms))
print(sum(t <= 100 for t in ms), len(ms))
