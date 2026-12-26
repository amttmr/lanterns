cases = [(0.1, False), (0.6, False), (0.7, True), (0.9, True)]
for t in (0.5, 0.8):
    fp = sum(s >= t and not risk for s, risk in cases)
    fn = sum(s < t and risk for s, risk in cases)
    print(t, fp, fn)
