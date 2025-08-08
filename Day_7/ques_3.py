students = {
    'Alice': 85,
    'Bob': 92,
    'Charlie': 92,
    'David': 75
}

highest = max(students.values())

print("Topper(s):")
for name in students:
    if students[name] == highest:
        print(name)
