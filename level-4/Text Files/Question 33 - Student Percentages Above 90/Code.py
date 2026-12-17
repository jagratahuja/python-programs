# Program ID: Question 33
# Exercise Type: Student Percentages Above 90
# Tasks Included:
# - Task 1: Write five student records to toppers.txt and display the records above 90 percent

# Original code starts below

# Program to input details of five students, write them to toppers.txt,
# then read and display records with percentage greater than 90%

# Writing student records to the file
f = open("toppers.txt", "w")

for i in range(5):
    name = input("Enter the name of student " + str(i + 1) + ": ")
    percentage = input("Enter the percentage of " + name + ": ")
    f.write(name + "," + percentage + "\n")

f.close()
print("\nStudent records written to toppers.txt successfully.")

# Reading and filtering records
print("\nStudents with percentage greater than 90%:")
print("-" * 30)

f = open("toppers.txt", "r")
lines = f.readlines()
f.close()

found = False
for line in lines:
    line = line.strip()
    if line != "":
        parts = line.split(",")
        name = parts[0]
        percentage = float(parts[1])
        if percentage > 90:
            print("Name:", name, "| Percentage:", percentage, "%")
            found = True

if not found:
    print("No student has a percentage greater than 90%.")
