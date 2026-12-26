needed = {"runbook","design","evidence","limits"}
delivered = {"runbook","design","evidence"}
print(sorted(needed - delivered))
delivered.add("limits")
print(needed <= delivered)
