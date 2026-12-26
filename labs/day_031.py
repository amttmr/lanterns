truth = [1, 1, 1, 0, 0]
guess = [1, 0, 0, 1, 0]
tp = sum(t == p == 1 for t, p in zip(truth, guess))
precision = tp / sum(guess)
recall = tp / sum(truth)
f1 = 2 * precision * recall / (precision + recall)
print(precision, round(recall, 3), f1)
