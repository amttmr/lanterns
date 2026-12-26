x = [2, 1]
weights = [[1, -1], [-2, 1]]
biases = [0, 1]
for row, bias in zip(weights, biases):
    z = sum(w * v for w, v in zip(row, x)) + bias
    print(z, max(0, z))
