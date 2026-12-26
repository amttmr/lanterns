runs = {"chain": [(1, 1), (1, 1), (0, 1)],
        "agent": [(1, 1), (1, 2), (1, 2)]}
for name, rows in runs.items():
    wins = sum(ok for ok, calls in rows)
    work = sum(calls for ok, calls in rows)
    print(name, wins, round(wins / work, 2))
