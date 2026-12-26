def route(scores, threshold):
    best = max(scores.values())
    leaders = [key for key, score in scores.items() if score == best]
    if best < threshold or len(leaders) != 1:
        return "abstain"
    return leaders[0]

print(route({"loans": 0.8, "other": 0.2}, 0.7))
print(route({"loans": 0.4, "other": 0.6}, 0.7))
