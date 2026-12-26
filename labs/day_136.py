import json
body = json.loads('{"question": "  Weekday hours? "}')
question = body["question"].strip()
print(200 if question else 422, question)
