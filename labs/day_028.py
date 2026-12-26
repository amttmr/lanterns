x, y = 2, 6
w, rate = 0.0, 0.1
for _ in range(3):
    error = w * x - y
    gradient = 2 * error * x
    w -= rate * gradient
    print(round(w, 3), round((w * x - y) ** 2, 4))
