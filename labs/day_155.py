rows = [{"id": 1}, {"id": 2, "rev": 3}]
for _ in range(2):
    for row in rows:
        row.setdefault("rev", 1)
print([r["rev"] for r in rows])
