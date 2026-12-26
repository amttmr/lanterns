from math import sqrt
actual = [7, 9, 11]
predicted = [7, 6, 14]
errors = [a - b for a, b in zip(actual, predicted, strict=True)]
mae = sum(abs(e) for e in errors) / len(errors)
mse = sum(e * e for e in errors) / len(errors)
print(mae, mse, round(sqrt(mse), 3))
