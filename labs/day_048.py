pieces = ["Loan", " books", "."]
vocab = {piece: i for i, piece in enumerate(pieces)}
ids = [vocab[p] for p in ["Loan", " books", "."]]
print(ids)
print("".join(pieces[i] for i in ids))
