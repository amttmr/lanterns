def safe(path):
    return (path[-2:] == ["verify", "release"]
            and set(path[:-2]) == {"loans", "devices"}
            and len(path) == 4)

print(safe(["devices", "loans", "verify", "release"]))
print(safe(["loans", "write", "verify", "release"]))
