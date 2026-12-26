import json
raw = '{"doc_id":"LOAN","text":"  "}'
record = json.loads(raw)
try:
    if not record["text"].strip():
        raise ValueError("Empty policy")
except ValueError as error:
    print(error)
