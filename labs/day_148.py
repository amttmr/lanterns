runs = [("base", .72, 6), ("tree", .72, 3), ("net", .70, 2)]
winner = max(runs, key=lambda r: (r[1], -r[2]))
print(winner[0], winner[1])
