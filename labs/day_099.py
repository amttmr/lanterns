remaining = 2
seen = set()
for question in ["Books?", " books? ", "Hours?"]:
    key = question.strip().casefold()
    if key in seen or remaining == 0:
        break
    seen.add(key)
    remaining -= 1
print(len(seen), remaining)
