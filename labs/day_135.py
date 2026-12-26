rows = [("chain", 8, 0, 10), ("agent", 9, 0, 18),
        ("team", 10, 1, 24)]
eligible = [(calls, name) for name, wins, violations, calls in rows
            if wins >= 9 and violations == 0]
print(min(eligible) if eligible else "hold")
