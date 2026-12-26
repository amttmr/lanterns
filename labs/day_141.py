pixels = [[0, 0, 8, 8], [2, 2, 6, 6]]
patches = [sum(row[i:i+2]) / 2 for row in pixels for i in (0, 2)]
print(patches)
