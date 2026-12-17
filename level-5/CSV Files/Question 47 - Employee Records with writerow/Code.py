# Program ID: Question 47
# Exercise Type: Employee Records with writerow
# Tasks Included:
# - Task 1: Write a CSV header and one row for each employee entered

# Original code starts below

# Program to create a CSV file containing employee records using writerow()

import csv

f = open("employees.csv", "w", newline="")
writer = csv.writer(f)

writer.writerow(["Emp_No", "Name", "Designation", "Salary"])

n = int(input("Enter the number of employees: "))

for i in range(n):
    print("\nEmployee", i + 1)
    eno = input("Enter employee number: ")
    name = input("Enter employee name: ")
    designation = input("Enter designation: ")
    salary = input("Enter salary: ")
    writer.writerow([eno, name, designation, salary])

f.close()
print("\nEmployee records have been written to employees.csv using writerow().")
