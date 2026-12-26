indexes = {"old": {"hours", "loan1"}, "new": {"hours", "loan2"}}
revoked = {"loan1"}
current = "old"
print(sorted(indexes[current] - revoked))
current = "new"
print(sorted(indexes[current] - revoked))
