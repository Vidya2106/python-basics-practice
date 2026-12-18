fruits = {"Apple", "Mango", "Banana", "Orange"}
print(fruits)
print(type(fruits))
print(len(fruits))

numbers = {10, 20, 20, 30, 30, 40}
print(numbers)

subjects = {"Python", "SQL", "Excel"}

subjects.add("Power BI")
subjects.update(["Java", "C++"])

print(subjects)

colors = {"Red", "Blue", "Green", "Yellow"}

colors.remove("Blue")
colors.discard("Pink")

print(colors)

A = {10, 20, 30, 40}
B = {30, 40, 50, 60}

print(A.union(B))
print(A.intersection(B))
print(A.difference(B))
print(A.symmetric_difference(B))