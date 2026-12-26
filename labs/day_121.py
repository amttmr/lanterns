approved = {"lookup_policy": ("code",)}
offers = {"lookup_policy": ("code", "tenant"), "write": ("text",)}
usable = [name for name, args in offers.items()
          if approved.get(name) == args]
print(usable)
