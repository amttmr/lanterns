cases = [(0.9, True), (0.8, False), (0.6, True), (0.4, False)]
for threshold in [0.5, 0.85]:
    kept = [right for score, right in cases if score >= threshold]
    print(len(kept) / len(cases), round(sum(kept) / len(kept), 3))
