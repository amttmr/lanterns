resources = {"lantern://north/HOURS": "09:00"}
for uri in ["lantern://north/HOURS", "lantern://north/STAFF"]:
    print(resources.get(uri, "unavailable"))
