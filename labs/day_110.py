from copy import deepcopy
base = {"events": ["classify"], "query": "books"}
fork = deepcopy(base)
fork["events"].append("rewrite")
fork["query"] = "standard books"
print(base["events"])
print(fork["events"])
