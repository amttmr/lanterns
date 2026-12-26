import json
from hashlib import sha256
def fingerprint(row):
    raw = json.dumps(row, sort_keys=True).encode()
    return sha256(raw).hexdigest()
a = {"label": "hours", "id": 1}
print(fingerprint(a) == fingerprint(dict(reversed(list(a.items())))))
print(fingerprint(a) == fingerprint(dict(a, label="loans")))
