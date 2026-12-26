required = {"read","cite","approve","restore"}
results = {"read":True,"cite":True,"approve":False}
print(sorted(required - {k for k,v in results.items() if v}))
