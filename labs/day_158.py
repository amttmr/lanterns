pairs = [(1,1), (0,1), (0,0), (1,1)]
print(sum(a == b for a,b in pairs) / len(pairs))
print(sum(a == 0 and b == 1 for a,b in pairs))
