needed = "LOAN"
stages = [("retrieved", {"LOAN", "DEVICE"}), ("packed", {"DEVICE"}),
          ("cited", {"DEVICE"})]
for stage, ids in stages:
    if needed not in ids:
        print("first miss", stage)
        break
