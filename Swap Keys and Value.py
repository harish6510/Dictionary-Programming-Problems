d = {"a": 10, "b": 20, "c": 30}
result = {}

for key, value in d.items():
    result[value] = key

print("Swapped dictionary:", result)
