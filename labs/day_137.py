sessions = {"a": ("north", "reader"), "s": ("north", "staff")}
for key in ["missing", "a", "s"]:
    identity = sessions.get(key)
    if identity is None:
        print(401)
    else:
        print(200 if identity == ("north", "staff") else 403)
