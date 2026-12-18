subjects = ["Python", "SQL", "Excel", "Power BI"]

print(subjects)
print(subjects[0])
print(subjects[2])
print(subjects[3])
subjects.append("Machine Learning")
subjects[0]="Java"
print(subjects)
subjects.insert(1,"apple")
print(subjects)
subjects.extend(["banana","mango"])
print(subjects)

print(subjects[1:5:3])
