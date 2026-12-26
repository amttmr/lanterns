wanted = {"app": "1", "model": "3"}
actual = {"app": "1", "model": "4", "extra": "1"}
names = wanted.keys() | actual.keys()
print(sorted(k for k in names if wanted.get(k) != actual.get(k)))
