# Program ID: Question 44
# Exercise Type: CSV Percentages Above 75
# Tasks Included:
# - Task 1: Skip the header in stud.csv and display the students scoring above 75 percent

# Original code starts below

# Program to read a CSV file and display students whose percentage is greater than 75%

import csv

f = open("stud.csv", "r")
reader = csv.reader(f)

header = next(reader)

print("Students with percentage greater than 75%:")
print("=" * 50)

found = False
for row in reader:
    percentage = float(row[2])
    if percentage > 75:
        print("Admission No:", row[0], "| Name:", row[1], "| Percentage:", row[2], "%")
        found = True

f.close()

if not found:
    print("No student has a percentage greater than 75%.")
