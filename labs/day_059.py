import json
samples = ['{"intent":"hours"}', '{"intent":"admin"}']
for sample in samples:
    obj = json.loads(sample)
    valid = set(obj) == {"intent"} and obj["intent"] in {"hours", "loans", "devices", "other"}
    print(valid)
