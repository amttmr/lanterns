turns = iter([("lookup", "books"), ("finish", "21 days")])
facts = {"books": "21 days"}
observations = []
for action, value in turns:
    if action == "lookup":
        observations.append(facts[value])
    elif action == "finish":
        print(value if value in observations else "insufficient")
        break
