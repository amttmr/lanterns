seen = set()
for key in ["north:v2", "north:v2", "south:v1"]:
    if key not in seen:
        print("index", key)
        seen.add(key)
