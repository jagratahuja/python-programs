# Program ID: Question 39
# Exercise Type: Reading Employee Records
# Tasks Included:
# - Task 1: Read and display the records in emp.dat and report the total count

# Original code starts below

# Program to read records from emp.dat and display each employee's details

import pickle

try:
    f = open("emp.dat", "rb")
except FileNotFoundError:
    print("Error: emp.dat not found!")
else:
    print("Employee Records")
    print("=" * 40)
    count = 0
    try:
        while True:
            record = pickle.load(f)
            count += 1
            print("Employee", count)
            print("Employee Number:", record[0])
            print("Name:", record[1])
            print("Salary:", record[2])
            print("-" * 40)
    except EOFError:
        pass
    f.close()
    print("\nTotal records displayed:", count)
