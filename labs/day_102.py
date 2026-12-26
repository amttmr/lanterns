def choose(intent, confidence):
    if intent == "other" or confidence < 0.70:
        return "clarify"
    return "retrieve"

print(choose("loans", 0.91))
print(choose("devices", 0.54))
