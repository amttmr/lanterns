families = ["a", "b", "c", "d", "e", "f"]
for k in range(3):
    held = families[k::3]
    train = [g for g in families if g not in held]
    print(held, len(train))
