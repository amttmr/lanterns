version = 4
for displayed in [4, 4]:
    if displayed != version:
        print("stale")
    else:
        version += 1
        print("accepted", version)
