hits = [("north/LOAN/v2#0", "Standard books are due in 21 days.")]
documents = [{"id": key, "text": body} for key, body in hits]
for doc in documents:
    print(f"[{doc['id']}] {doc['text']}")
