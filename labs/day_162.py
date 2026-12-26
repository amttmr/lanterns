cache = {("north", "ana", 1, "due"): "21 days"}
for identity, revision in [("ana",1), ("ben",1), ("ana",2)]:
    print(cache.get(("north", identity, revision, "due"), "miss"))
