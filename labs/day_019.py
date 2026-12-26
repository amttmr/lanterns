prior = 0.25
due_given_loans = 0.60
due_given_rest = 0.20
joint = prior * due_given_loans
evidence = joint + (1 - prior) * due_given_rest
print(round(evidence, 2), round(joint / evidence, 2))
