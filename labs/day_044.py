best, misses = float("inf"), 0
for epoch, loss in enumerate([0.9, 0.6, 0.7, 0.8], 1):
    if loss < best:
        best, best_epoch, misses = loss, epoch, 0
    else:
        misses += 1
    if misses == 2:
        break
print(best_epoch, epoch)
