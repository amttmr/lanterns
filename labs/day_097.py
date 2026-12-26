requests = [("c1", "books"), ("c2", "hours")]
results = [("c2", "09:00"), ("c1", "21 days")]
by_id = dict(results)
for key, topic in requests:
    print(topic, by_id[key])
