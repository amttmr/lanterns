prefs = {("north", "ana"): ("short", 30)}

def style(owner, now):
    value, expiry = prefs.get(owner, ("normal", 0))
    return value if now < expiry else "normal"

print(style(("north", "ana"), 29))
print(style(("north", "ana"), 30))
