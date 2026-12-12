d1 = {"a": 10, "b": 20}
d2 = {"c": 30, "d": 40}

result = d1.copy()

for i in d2:
    result[i] = d2[i]

print("Merged dictionary:", result)
