prefix, steps = 8, 3
recomputed = sum(prefix + i for i in range(steps))
cached = prefix + steps - 1
print(recomputed, cached)
print("positions saved", recomputed - cached)
