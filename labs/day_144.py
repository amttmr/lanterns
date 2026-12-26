for samples in (["A", "A", "A", "A"], ["A", "B", "C", "A"]):
    coverage = len(set(samples)) / 4
    print(len(set(samples)), coverage)
