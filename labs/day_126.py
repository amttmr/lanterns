def gate(question, allowed, has_evidence):
    if not question.strip():
        return "invalid"
    if not allowed:
        return "blocked"
    return "verify" if has_evidence else "insufficient"

print(gate("Ticket", False, False))
print(gate("Fees?", True, False))
