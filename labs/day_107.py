import json
record = {"next": "search", "intent": "hours"}
saved = json.dumps(record)
record.clear()
restored = json.loads(saved)
print(restored["next"], restored["intent"])
