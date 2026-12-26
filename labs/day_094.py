import json
reply = json.loads('{"citations":["south/LOAN/v1#0"]}')
retrieved = {"north/LOAN/v2#0"}
ids = reply["citations"]
print(bool(ids) and set(ids) <= retrieved)
