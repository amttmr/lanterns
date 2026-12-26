a = [1, 1, 0, 0, 1]
b = [1, 0, 1, 1, 1]
d = [y-x for x,y in zip(a,b)]
print(d.count(1), d.count(-1), sum(d)/len(d))
