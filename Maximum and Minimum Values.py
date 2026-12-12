d = {"a": 10, "b": 50, "c": 20, "d": 5}

largest = float("-inf")
smallest = float("inf")

for i in d.values():
    if i > largest:
        largest = i

    if i < smallest:
        smallest = i

print("Maximum value:", largest)
print("Minimum value:", smallest)
