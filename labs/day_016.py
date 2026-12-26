from collections import deque
links = {"home": ["books", "desk"], "books": ["home", "LOAN"], "desk": []}
queue = deque([["home"]])
seen = {"home"}
while queue:
    path = queue.popleft()
    if path[-1] == "LOAN":
        print(" -> ".join(path))
        break
    for node in links[path[-1]]:
        if node not in seen:
            seen.add(node)
            queue.append(path + [node])
