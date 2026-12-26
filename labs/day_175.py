def route(auth, dense, lexical):
    if not auth:
        return "stop"
    return "dense" if dense else "lexical" if lexical else "unavailable"
print(route(True, False, True))
print(route(False, True, True))
