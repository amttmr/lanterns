train = [("q1", "g1"), ("q2", "g2")]
valid = [("q3", "g1"), ("q4", "g3")]
seen = {gid for _, gid in train}
held = {gid for _, gid in valid}
print(sorted(seen & held))
