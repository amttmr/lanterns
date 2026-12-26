required = ["unit", "scope", "rag"]
results = {"unit": True, "scope": True}
print(all(results.get(k, False) for k in required))
results["rag"] = True
print(all(results.get(k, False) for k in required))
