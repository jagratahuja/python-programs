# Program ID: Question 38
# Exercise Type: Writing Employee Records
# Tasks Included:
# - Task 1: Store employee numbers, names and salaries as successive pickled records in emp.dat

# Original code starts below

# Program to create a binary file named emp.dat, input employee details
# and store the records using pickling

import pickle

f = open("emp.dat", "wb")

n = int(input("Enter the number of employees: "))

for i in range(n):
    print("\nEmployee", i + 1)
    eno = int(input("Enter employee number: "))
    name = input("Enter employee name: ")
    salary = float(input("Enter employee salary: "))
    record = [eno, name, salary]
    pickle.dump(record, f)

f.close()
print("\nEmployee records have been written to emp.dat successfully.")
