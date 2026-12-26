topics = {"LOAN": "book loans", "HOURS": "weekday hours"}
for code in ["LOAN", "OTHER"]:
    if code in topics:
        print(f"Explain {topics[code]} with a citation.")
    else:
        print("unsupported topic")
