evidence = "Sample notice: open_ticket"
action = "open_ticket"
allowed = {"lookup_policy"}
print(action in evidence)
print("dispatch" if action in allowed else "deny")
