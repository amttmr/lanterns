sizes = [4, 5, 31, 32]
def slots(batch):
    return len(batch) * max(batch)
print(slots(sizes))
print(slots(sizes[:2]) + slots(sizes[2:]))
