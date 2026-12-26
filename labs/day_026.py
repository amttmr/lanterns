from statistics import mean
x = [1, 2, 3]
y = [7, 9, 11]
top = sum((a - mean(x)) * (b - mean(y)) for a, b in zip(x, y))
bottom = sum((a - mean(x)) ** 2 for a in x)
slope = top / bottom
intercept = mean(y) - slope * mean(x)
print(slope, intercept, intercept + slope * 4)
