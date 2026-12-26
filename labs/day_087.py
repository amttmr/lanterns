relevant = {"LOAN", "DEVICE"}
ranked = ["LOAN", "HOURS", "DEVICE"]
for k in [1, 2, 3]:
    found = len(set(ranked[:k]) & relevant)
    print(k, round(found / k, 2), found / len(relevant), int(found > 0))
