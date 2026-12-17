# Program ID: Question 34
# Exercise Type: Appending Student Records
# Tasks Included:
# - Task 1: Append new student records to toppers.txt and display the complete file

# Original code starts below

# Program to append additional student records to an existing text file
# and then display the complete contents of the file

# Appending records
n = int(input("How many student records do you want to add? "))

f = open("toppers.txt", "a")
for i in range(n):
    name = input("Enter the name of student: ")
    percentage = input("Enter the percentage: ")
    f.write(name + "," + percentage + "\n")
f.close()

print("\nRecords appended successfully.")

# Displaying all records
print("\nComplete contents of toppers.txt:")
print("-" * 35)

f = open("toppers.txt", "r")
content = f.read()
print(content)
f.close()
