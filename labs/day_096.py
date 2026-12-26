def valid(args):
    return (set(args) == {"question"}
            and isinstance(args["question"], str)
            and bool(args["question"].strip()))

print(valid({"question": "Books?"}))
print(valid({"question": "Books?", "role": "staff"}))
