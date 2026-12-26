from collections import Counter
words = ["loan", "loft", "log"]
pairs = Counter(pair for word in words for pair in zip(word, word[1:]))
pair, count = pairs.most_common(1)[0]
print("".join(pair), count)
print(["".join(pair), *words[0][2:]])
