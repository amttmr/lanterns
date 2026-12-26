from hashlib import sha256
seen = {}
for tenant, data in [("north", b"21"), ("north", b"21"), ("south", b"7")]:
    key = (tenant, "LOAN", 2 if tenant == "north" else 1)
    digest = sha256(data).hexdigest()
    print("skip" if seen.get(key) == digest else "stage")
    seen[key] = digest
