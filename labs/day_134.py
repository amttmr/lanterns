from itertools import product
actors = [("north", "reader"), ("north", "staff"), ("south", "reader")]
cases = list(product(actors, [False, True], ["approve", "deny"]))
writes = [actor for actor, expired, choice in cases
          if actor == ("north", "staff")
          and not expired and choice == "approve"]
print(len(cases), len(writes))
