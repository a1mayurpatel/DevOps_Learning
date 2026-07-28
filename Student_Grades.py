# New Dictionary of Students
students = {
    'Harry' : 68,
    'Joy' : 75,
    'Het' : 96,
    'Mahesh' : 82
}

# Added new student to Dictionary
students.update({"Mayur" : 85})

print(students)

# Update existing student Grade
students['Harry'] = 100

# Print all students
for i in students:
    print(students[i])