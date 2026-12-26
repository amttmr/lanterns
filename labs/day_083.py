source = {"north/LOAN/v2#0": "Standard books are due in 21 days."}
claims = [{"text": text, "citation": key} for key, text in source.items()]
for claim in claims:
    print(claim["text"], "[" + claim["citation"] + "]")
