# Program ID: Question 42
# Exercise Type: Writing Student CSV Records
# Tasks Included:
# - Task 1: Write a header and the entered student records to stud.csv

# Original code starts below

# Program to create a CSV file named stud.csv and write student details

import csv

f = open("stud.csv", "w", newline="")
writer = csv.writer(f)

writer.writerow(["Admission_No", "Name", "Percentage"])

n = int(input("Enter the number of students: "))

for i in range(n):
    print("\nStudent", i + 1)
    adm_no = input("Enter admission number: ")
    name = input("Enter student name: ")
    percentage = input("Enter percentage: ")
    writer.writerow([adm_no, name, percentage])

f.close()
print("\nStudent records have been written to stud.csv successfully.")
