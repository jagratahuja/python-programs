# Program ID: Question 45
# Exercise Type: Average Student Percentage
# Tasks Included:
# - Task 1: Add the student percentages in stud.csv and calculate the average across all records

# Original code starts below

# Program to read a CSV file and calculate the average percentage of all students

import csv

f = open("stud.csv", "r")
reader = csv.reader(f)

total = 0
count = 0

for row in reader:
    total += float(row[2])
    count += 1

f.close()

if count > 0:
    average = total / count
    print("Total students:", count)
    print("Sum of percentages:", total)
    print("Average percentage:", round(average, 2))
else:
    print("No student records found in the file.")
