backup, failure, ready = 90, 100, 126
gap, downtime = failure-backup, ready-failure
print(gap, downtime)
print(gap <= 15 and downtime <= 30)
