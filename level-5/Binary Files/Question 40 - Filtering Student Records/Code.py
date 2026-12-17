# Program ID: Question 40
# Exercise Type: Filtering Student Records
# Tasks Included:
# - Task 1: Read student.dat and display students with percentages above 75

# Original code starts below

# Program to read student.dat and display students whose percentage is greater than 75%

import pickle

try:
    f = open("student.dat", "rb")
except FileNotFoundError:
    print("Error: student.dat not found!")
else:
    print("Students with percentage greater than 75%:")
    print("=" * 45)
    found = False
    try:
        while True:
            record = pickle.load(f)
            if record[2] > 75:
                print("Admission Number:", record[0])
                print("Name:", record[1])
                print("Percentage:", record[2], "%")
                print("-" * 45)
                found = True
    except EOFError:
        pass
    f.close()
    if not found:
        print("No student has a percentage greater than 75%.")
