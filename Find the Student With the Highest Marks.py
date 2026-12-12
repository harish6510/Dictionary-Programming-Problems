students = {}
n = int(input("Enter number of students: "))

for i in range(n):
    name = input("Enter student name: ")
    marks = int(input("Enter marks: "))
    students[name] = marks

highest = float("-inf")
topper = ""

for name in students:
    if students[name] > highest:
        highest = students[name]
        topper = name

if students:
    print("Topper:", topper)
    print("Highest marks:", highest)
else:
    print("No students entered")
