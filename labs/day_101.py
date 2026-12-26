def normalize(state):
    return {"clean": state["question"].strip()}

start = {"question": "  Books?  "}
after = start | normalize(start)
print(after["clean"])
print("clean" in start)
