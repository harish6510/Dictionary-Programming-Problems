d = {"a": 30, "b": 10, "c": 20}

result = dict(sorted(d.items(), key=lambda x: x[1]))

print("Sorted dictionary:", result)
