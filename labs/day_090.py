base = {"books": 1, "fees": 1, "devices": 0}
change = {"books": 0, "fees": 1, "devices": 1}
print(sum(base.values()), sum(change.values()))
print([k for k in base if change[k] < base[k]])
