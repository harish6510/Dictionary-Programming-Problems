d = {"a": 10, "b": 20, "c": 30}

key = input("Enter key to remove: ")

if key in d:
    del d[key]
    print("Updated dictionary:", d)
else:
    print("Key not found")
