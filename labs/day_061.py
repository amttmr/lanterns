tokens = [10, 11, 12, 21, 2, 0]
start, end = 3, 5
labels = [tok if start <= i < end else -100 for i, tok in enumerate(tokens)]
print(labels)
print(sum(v != -100 for v in labels))
