from math import exp, log
positive = 0.8
for negative in (0.1, 0.75):
    scores = [exp(x / 0.2) for x in (positive, negative)]
    print(round(-log(scores[0] / sum(scores)), 3))
