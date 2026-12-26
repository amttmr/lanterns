turns = [("older", 8), ("call + reply", 5), ("latest", 3)]
left, kept = 8, []
for title, cost in reversed(turns):
    if cost > left:
        break
    kept.insert(0, title)
    left -= cost
print(kept)
