messages = [
    {"id": 1, "method": "initialize"},
    {"method": "notifications/initialized"},
    {"id": 2, "method": "tools/list"},
]
for event in messages:
    print(event.get("id", "-"), event["method"])
