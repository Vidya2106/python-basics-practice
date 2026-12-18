student = {
    "name": "Vivi",
    "age": 21,
    "course": "Computer Science",
    "marks": 90
}

print(student)
print(type(student))
print(len(student))

student = {
    "name": "Vivi",
    "age": 21,
    "marks": 90
}

print(student["name"])
print(student.get("marks"))

student = {
    "name": "Vivi",
    "age": 21
}

student["city"] = "Chennai"
student["course"] = "Python"

print(student)

student = {
    "name": "Vivi",
    "age": 21,
    "course": "Python"
}

print(student.keys())
print(student.values())
print(student.items())