def accept(steps):
    unique = list(dict.fromkeys(steps))
    if 0 < len(unique) <= 2 and set(unique) <= {"LOAN", "DEVICE"}:
        return unique
    return []

print(accept(["LOAN", "LOAN", "DEVICE"]))
print(accept(["DEVICE", "WRITE"]))
