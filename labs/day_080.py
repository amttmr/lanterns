pairs = [("LOAN", 0.2), ("DEVICE", 0.9), ("DEVICE", 0.8)]
seen = set()
for key, score in sorted(pairs, key=lambda p: -p[1]):
    if key not in seen:
        print(key, score)
        seen.add(key)
