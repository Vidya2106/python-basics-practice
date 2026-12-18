students = {
    "Vivi": 90,
    "Anu": 85,
    "Priya": 75,
    "Riya": 60
}

for name, marks in students.items():
    if marks >= 90:
        grade = "A"
    elif marks >= 80:
        grade = "B"
    elif marks >= 70:
        grade = "C"
    else:
        grade = "D"

    print(name, marks, grade)