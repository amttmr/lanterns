x, w, target = 3.0, 2.0, 5.0
def loss(weight):
    return (weight * x - target) ** 2

slope = 2 * (w * x - target) * x
h = 0.0001
estimate = (loss(w + h) - loss(w - h)) / (2 * h)
print(slope, round(estimate, 4))
