exact = ["a", "b", "c", "d"]
approx = ["d", "a", "e", "c"]
common = set(exact) & set(approx)
print(sorted(common))
print(len(common) / len(exact))
