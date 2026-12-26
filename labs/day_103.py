def merge(left, right):
    out = left.copy()
    for key, score in right.items():
        out[key] = max(score, out.get(key, score))
    return out

a, b = {"LOAN": 3}, {"LOAN": 2, "HOURS": 1}
print(merge(a, b) == merge(b, a))
print(merge(a, b)["LOAN"])
