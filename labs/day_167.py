pred = {1:"hours", 2:"loans", 3:"hours", 4:"other"}
truth = {1:"hours", 3:"devices"}
joined = pred.keys() & truth.keys()
print(len(joined)/len(pred))
print(sum(pred[k] == truth[k] for k in joined)/len(joined))
