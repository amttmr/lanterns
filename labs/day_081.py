question = "When are books and laptops due?"
subjects = ["books", "laptops"]
parts = [f"When are {s} due?" for s in subjects if s in question]
print(parts)
print(len(parts))
