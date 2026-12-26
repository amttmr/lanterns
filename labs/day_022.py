from collections import Counter
vocabulary = ["book", "due", "laptop"]
for text in ["book book due", "tablet"]:
    counts = Counter(text.split())
    print([counts[word] for word in vocabulary])
