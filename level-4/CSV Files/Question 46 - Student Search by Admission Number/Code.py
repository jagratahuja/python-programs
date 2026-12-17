# Program ID: Question 46
# Exercise Type: Student Search by Admission Number
# Tasks Included:
# - Task 1: Find a student in stud.csv by admission number and display the matching record

# Original code starts below

# Program to search for a student's record in a CSV file using admission number

import csv

search_adm = input("Enter the admission number to search: ")

f = open("stud.csv", "r")
reader = csv.reader(f)

header = next(reader)

found = False
for row in reader:
    if row[0] == search_adm:
        print("\nRecord found!")
        print("Admission Number:", row[0])
        print("Name:", row[1])
        print("Percentage:", row[2], "%")
        found = True
        break

f.close()

if not found:
    print("No record found with admission number:", search_adm)
