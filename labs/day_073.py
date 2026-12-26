words = "one renewal unless on hold".split()
width, overlap = 3, 1
start = 0
while start < len(words):
    print(start, " ".join(words[start:start + width]))
    if start + width >= len(words):
        break
    start += width - overlap
