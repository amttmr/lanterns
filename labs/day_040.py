value = 0.0
for visits, reward in enumerate([1, 0, 1], start=1):
    value += (reward - value) / visits
    print(round(value, 3))
