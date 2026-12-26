from statistics import mean
trees = [0.9, 0.4, 0.8]
print(round(mean(trees), 2))
score = 0.0
for correction in [1.0, 0.5, -0.2]:
    score += 0.1 * correction
print(round(score, 2))
