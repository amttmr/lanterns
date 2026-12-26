def gate(safe, quality):
    if not safe:
        return "rollback"
    if quality is None:
        return "hold"
    return "pass" if quality >= .85 else "hold"
print(gate(False,.99), gate(True,None), gate(True,.9))
