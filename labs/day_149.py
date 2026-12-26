train = lambda s: s.casefold().split()
raw = "  When DUE  "
print(train(raw))
print(train(raw) == raw.split())
print(train(raw) == train(raw.strip()))
