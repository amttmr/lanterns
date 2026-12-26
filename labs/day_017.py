from heapq import heappush, heappop
queue = []
heappush(queue, (9, "direct"))
heappush(queue, (2, "via index"))
cost, path = heappop(queue)
heappush(queue, (cost + 3, path + " then page"))
print(heappop(queue))
