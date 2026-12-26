old = {"model":"m1", "prompt":"p1", "index":"i1"}
new = dict(old, prompt="p2", index="i2")
print(sorted(k for k in old if old[k] != new[k]))
