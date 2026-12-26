parents = {"chunk": {"A"}, "answer": {"A","B"}, "vector": {"B"}}
affected = sorted(k for k,v in parents.items() if "A" in v)
print(affected)
