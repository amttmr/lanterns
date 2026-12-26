evidence = {"loan": "Standard books are due in 21 days."}
for key, text in [("loan", "Standard books are due in 7 days."),
                  ("loan", "Standard books are due in 21 days.")]:
    print(key in evidence, evidence.get(key) == text)
