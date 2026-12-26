failures = 0
for healthy in [False, False, True]:
    if failures >= 2:
        print("open")
        continue
    failures = 0 if healthy else failures + 1
    print("ok" if healthy else "timeout")
