entries = []
def review(decision=None):
    entries.append("entered")
    return "waiting" if decision is None else decision

print(review())
print(review("deny"))
print(len(entries))
