from math import log
docs = ["due book", "due laptop", "due date"]
for term in ["due", "book"]:
    df = sum(term in d.split() for d in docs)
    idf = log((1 + len(docs)) / (1 + df)) + 1
    print(term, round(docs[0].split().count(term) * idf, 3))
