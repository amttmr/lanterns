groups = {"common": (89,90), "paraphrase": (3,10)}
print(sum(a for a,b in groups.values()) / sum(b for a,b in groups.values()))
print(min(a/b for a,b in groups.values()))
