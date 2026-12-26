def progress(events):
    labels = {"search": "Searching", "check": "Checking"}
    for name, value in events:
        if name in labels:
            yield labels[name]

events = [("search", 2), ("draft", "raw text"), ("check", True)]
print(list(progress(events)))
