

print("----- LIST EXAMPLE -----")

# Creating a list
marks = [70, 80, 90]
print("Initial marks:", marks)

# Accessing list elements
print("First mark:", marks[0])
print("Last mark:", marks[-1])

# Modifying list (allowed)
marks[1] = 85
print("After modification:", marks)

# Adding elements
marks.append(95)
print("After append:", marks)

# Removing elements
marks.remove(70)
print("After remove:", marks)

# Looping through list
print("All marks:")
for m in marks:
    print(m)

print("\n----- TUPLE EXAMPLE -----")

# Creating a tuple
student_info = ("Akshay", 22, "Python")
print("Student info:", student_info)

# Accessing tuple elements
print("Name:", student_info[0])
print("Age:", student_info[1])

# Tuple is immutable (cannot modify)
# student_info[1] = 23   # ❌ This will cause an error

# Looping through tuple
print("Tuple values:")
for item in student_info:
    print(item)

print("\n----- DICTIONARY EXAMPLE -----")

# Creating a dictionary
student = {
    "name": "Akshay",
    "age": 22,
    "course": "Python"
}

print("Student dictionary:", student)

# Accessing dictionary values
print("Name:", student["name"])
print("Age:", student.get("age"))

# Modifying dictionary
student["age"] = 23
print("After age update:", student)

# Adding new key-value pair
student["city"] = "Pune"
print("After adding city:", student)

# Removing a key
student.pop("course")
print("After removing course:", student)

# Looping through dictionary
print("Dictionary keys and values:")
for key, value in student.items():
    print(key, ":", value)

print("\n----- REAL-WORLD COMBINED EXAMPLE -----")

# List of dictionaries (very common in real projects)
employees = [
    {"id": 1, "name": "Amit", "salary": 30000},
    {"id": 2, "name": "Neha", "salary": 35000},
    {"id": 3, "name": "Rahul", "salary": 40000}
]

for emp in employees:
    print(
        "ID:", emp["id"],
        "| Name:", emp["name"],
        "| Salary:", emp["salary"]
    )

