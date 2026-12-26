import json
request = {"jsonrpc": "2.0", "id": 1, "method": "tools/list"}
wire = json.dumps(request)
received = json.loads(wire)
print(received["method"], received["id"])
