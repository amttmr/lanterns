from math import log
docs = ["books due", "laptops due", "books renew"]
for term in ["books", "laptops", "due"]:
    frequency = sum(term in doc.split() for doc in docs)
    weight = log((1 + len(docs)) / (1 + frequency)) + 1
    print(term, round(weight, 2))
