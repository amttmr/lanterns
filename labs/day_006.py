questions = ["Books due?", " ", "Desk hours?"]
usable = []
for question in questions:
    if question.strip() != "":
        usable.append(question.strip())
print(len(usable), usable[0])
