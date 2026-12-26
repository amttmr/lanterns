parent = {"topic": "devices", "question": "When due?",
          "review_note": "staff only"}
handoff = {key: parent[key] for key in ("topic", "question")}
print(sorted(handoff))
print("review_note" in handoff)
