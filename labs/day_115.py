revision, outcome = 1, "pending"
for seen, decision in [(1, "approve"), (1, "deny")]:
    if seen == revision and outcome == "pending":
        outcome = decision
        revision += 1
        print("accepted")
    else:
        print("conflict")
print(outcome)
