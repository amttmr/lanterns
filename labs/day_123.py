def outcome(message):
    if message is None:
        return "transport"
    if "error" in message:
        return "protocol"
    return "tool" if message["result"].get("isError") else "ok"

for msg in [None, {"error": {}}, {"result": {"isError": True}}]:
    print(outcome(msg))
