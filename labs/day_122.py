mapping = {"loans": "LOAN", "hours": "HOURS", "devices": "DEVICE"}
def to_call(intent):
    if intent in mapping:
        return {"code": mapping[intent]}
    return None

print(to_call("loans"))
print(to_call("other"))
