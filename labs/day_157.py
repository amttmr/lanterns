required = {"21 days", "one renewal", "unless held"}
made = {"21 days", "one renewal", "free"}
hit = len(required & made)
print(hit, len(made - required), len(required - made))
