required = {"books", "devices"}
for allowed, found in [(True, {"books"}), (True, required), (False, required)]:
    if not allowed:
        print("blocked")
    else:
        print("answered" if required <= found else "insufficient")
