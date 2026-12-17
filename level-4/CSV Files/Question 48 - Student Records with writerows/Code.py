# Program ID: Question 48
# Exercise Type: Student Records with writerows
# Tasks Included:
# - Task 1: Collect student records in a list and write them to a CSV file together

# Original code starts below

# Program to write multiple student records into a CSV file using writerows()

import csv

f = open("students.csv", "w", newline="")
writer = csv.writer(f)

writer.writerow(["Roll_No", "Name", "Marks"])

n = int(input("Enter the number of students: "))
records = []

for i in range(n):
    print("\nStudent", i + 1)
    roll = input("Enter roll number: ")
    name = input("Enter student name: ")
    marks = input("Enter marks: ")
    records.append([roll, name, marks])

writer.writerows(records)

f.close()
print("\n" + str(n) + " student records have been written to students.csv using writerows().")
