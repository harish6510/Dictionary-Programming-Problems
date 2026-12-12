d = {"c": 30, "a": 10, "b": 20}
result = {}

for i in sorted(d):
    result[i] = d[i]

print("Sorted dictionary:", result)
