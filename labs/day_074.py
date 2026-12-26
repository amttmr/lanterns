expected = ["a", "b", "c"]
done = {"a", "c"}
missing = [key for key in expected if key not in done]
print(missing)
done.update(missing)
print(set(expected) == done)
