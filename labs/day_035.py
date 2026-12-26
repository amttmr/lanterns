cases = [("short", 1), ("short", 0), ("long", 1), ("long", 1)]
for group in ["short", "long"]:
    hits = [hit for kind, hit in cases if kind == group]
    print(group, len(hits), sum(hits) / len(hits))
