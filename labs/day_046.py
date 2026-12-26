from unicodedata import normalize
raw = "Cafe\u0301 loan"
clean = normalize("NFC", raw)
print(len(raw), len(clean))
print(len(clean.encode("utf-8")), len(clean.split()))
