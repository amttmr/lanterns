path = ["idle", "pending", "answered", "source"]
edges = list(zip(path, path[1:]))
print(len(edges), edges[-1])
print("ticket" in path)
