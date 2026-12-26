weights = [-0.9, 0.2, 1.7]
scale = 0.5
codes = [max(-3, min(3, round(w / scale))) for w in weights]
restored = [q * scale for q in codes]
print(codes)
print(restored)
