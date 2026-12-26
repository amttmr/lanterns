queries = ["borrow period", "standard book due"]
hits = {"standard book due": ["LOAN"]}
for attempt, question in enumerate(queries[:2], 1):
    evidence = hits.get(question, [])
    if evidence:
        break
print(attempt, evidence)
