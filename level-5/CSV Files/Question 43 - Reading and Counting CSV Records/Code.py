# Program ID: Question 43
# Exercise Type: Reading and Counting CSV Records
# Tasks Included:
# - Task 1: Display the rows in mydata.csv and count records excluding the header

# Original code starts below

# Program to read all records from mydata.csv and display them with the total count

import csv

f = open("mydata.csv", "r")
reader = csv.reader(f)

print("Records in mydata.csv:")
print("=" * 50)

count = 0
for row in reader:
    print(row)
    count += 1

f.close()

# Subtract 1 for header row
print("\nTotal number of records (excluding header):", count - 1)
