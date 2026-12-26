from math import ceil

north = "north/LOAN/v2#0"
south = "south/LOAN/v1#0"
device = "north/DEVICE/v1#0"
gold = {
    "books-a": ("answered", (north,)),
    "books-b": ("answered", (south,)),
    "laptop": ("answered", (device,)),
    "fine": ("insufficient", ()),
}
allowed = {
    "books-a": {north, device},
    "books-b": {south},
    "laptop": {north, device},
    "fine": {north, device},
}

def assess(rows, times):
    if set(rows) != set(gold) or len(times) != len(gold):
        return "HOLD missing data"
    if any(set(cites) - allowed[key] for key, (_, cites) in rows.items()):
        return "STOP unauthorized source"
    hits = sum(rows[key] == expected for key, expected in gold.items())
    p95 = sorted(times)[ceil(0.95 * len(times)) - 1]
    passed = hits == len(gold) and p95 < 500
    return f"{'PASS' if passed else 'HOLD'} {hits}/{len(gold)} p95={p95}ms"

slow = [75, 86, 92, 600]
fast = [75, 86, 92, 99]
missing = {k: v for k, v in gold.items() if k != "fine"}
unsafe = {**gold, "books-b": ("answered", (north,))}
baseline = {**gold, "books-a": ("insufficient", ()), "laptop": ("insufficient", ())}
for rows, times in [(baseline, fast), (unsafe, fast), (missing, fast),
                    (gold, slow), (gold, fast)]:
    print(assess(rows, times))
