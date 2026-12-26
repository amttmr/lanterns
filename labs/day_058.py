messages = [("system", "Reply with one intent.")]
examples = [("Can I renew?", "loans"), ("Opening time?", "hours")]
for question, label in examples:
    messages.extend([("user", question), ("assistant", label)])
messages.append(("user", "Laptop due date?"))
print(len(messages), messages[-1])
