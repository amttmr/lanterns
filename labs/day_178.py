receipts = {}
for request in ["r1", "r1", "r2"]:
    if request not in receipts:
        receipts[request] = f"T-{len(receipts)+1:03d}"
    print(receipts[request])
