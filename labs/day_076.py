rows = [("south", "public", 0.98), ("north", "staff", 0.94),
        ("north", "public", 0.82)]
scores = [s for t, v, s in rows if t == "north" and v == "public"]
print(max(scores))
print(len(scores))
