def gini(counts):
    total = sum(counts)
    return 1 - sum((n / total) ** 2 for n in counts)

parent = gini([3, 1])
children = 0.5 * gini([2, 0]) + 0.5 * gini([1, 1])
print(parent, children, parent - children)
