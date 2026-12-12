d = {"a": 10, "b": 20, "c": 30}

key = input("Enter key to update: ")

if key in d:
    value = int(input("Enter new value: "))
    d[key] = value
    print("Updated dictionary:", d)
else:
    print("Key not found")
