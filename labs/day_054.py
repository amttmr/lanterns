from math import exp, log
for logits in ([0, 0], [0, 2]):
    p = exp(logits[1]) / sum(exp(z) for z in logits)
    print(round(-log(p), 3))
