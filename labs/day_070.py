stored = ("mini", "rev1", 384, "unit")
for query in [stored, ("mini", "rev2", 384, "unit")]:
    print("compatible" if query == stored else "rebuild")
