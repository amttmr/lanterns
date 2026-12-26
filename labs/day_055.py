from math import exp
for temperature in (0.5, 3):
    weights = [exp(x / temperature) for x in [2, 1, 0]]
    kept, mass = 0, 0
    for weight in weights:
        kept += 1
        mass += weight / sum(weights)
        if mass >= 0.8:
            break
    print(temperature, kept)
