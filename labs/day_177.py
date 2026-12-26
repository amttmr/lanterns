policies = [(1,14,"retired"), (2,21,"active"), (3,28,"staged")]
current = [(v,d) for v,d,state in policies if state == "active"]
assert len(current) == 1
print(*current[0])
