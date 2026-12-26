texts = ["desk open", "book due"]
vocab = sorted({word for text in texts for word in text.split()})

def transform(text):
    words = text.split()
    return [words.count(word) for word in vocab]

print(vocab)
print(transform("book tomorrow"))
