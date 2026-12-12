d = {"a": 10, "b": 20, "c": 30}

key = input("Enter key to search: ")

if key in d:
    print("Key found")
    print("Value:", d[key])
else:
    print("Key not found")
