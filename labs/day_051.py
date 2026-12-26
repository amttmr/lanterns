table = [[0, 0], [2, 1]]
positions = [[0, 1], [1, 0]]
for index, token in enumerate([1, 1]):
    vector = [a + b for a, b in zip(table[token], positions[index])]
    print(vector)
