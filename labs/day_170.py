scores = {"a":[.9,.1], "b":[.51,.49], "c":[.7,.3]}
def margin(k):
    best, second = sorted(scores[k], reverse=True)[:2]
    return best-second
print(min(scores, key=margin))
