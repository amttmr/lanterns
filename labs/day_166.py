old = [0.5, 0.3, 0.2]
new = [0.2, 0.6, 0.2]
distance = sum(abs(a-b) for a,b in zip(old,new)) / 2
print(round(distance, 2))
