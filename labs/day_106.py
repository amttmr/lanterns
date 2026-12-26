threads = {}
owner = ("north", "ana", "chat1")
threads[owner] = {"topic": "books"}
for key in [owner, ("south", "ben", "chat1")]:
    print(threads.get(key, {}).get("topic", "unknown"))
