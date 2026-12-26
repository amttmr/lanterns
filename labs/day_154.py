ids = [0, 1, 4, 5, 18, 101]
print([n for n in ids if n % 100 < 5])
print(sum(n % 100 < 5 for n in range(1000)))
