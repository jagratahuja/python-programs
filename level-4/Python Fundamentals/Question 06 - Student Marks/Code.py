# Program ID: Question 06
# Exercise Type: Student Marks
# Tasks Included:
# - Task 1: Store five names and marks in a dictionary and display the students scoring above 75

# Original code starts below

# Program to store names and marks of five students in a dictionary
# and display the names of students who scored more than 75 marks

students = {}

for i in range(5):
    name = input("Enter the name of student " + str(i + 1) + ": ")
    marks = float(input("Enter the marks of " + name + ": "))
    students[name] = marks

print("\nStudents who scored more than 75 marks:")
found = False
for name in students:
    if students[name] > 75:
        print(name, "-", students[name])
        found = True

if not found:
    print("No student scored more than 75 marks.")
