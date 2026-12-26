prompt = [5, 17, 4]
sequence = [5, 17, 4, 8, 2]
new_ids = sequence[len(prompt):]
print(new_ids)
print("new tokens", len(new_ids))
