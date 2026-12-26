distances = {"DEVICE": 0.5, "LOAN": 0.1}
for key in sorted(distances, key=distances.get):
    print(key, round(1 - distances[key], 2))
