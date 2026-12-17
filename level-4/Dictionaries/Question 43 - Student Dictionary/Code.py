# Program ID: Question 43
# Exercise Type: Student Dictionary
# Tasks Included:
# - Task 1: Store each student name under its roll number

# Original code starts below

n=int(input("Enter number of students: "))
D={}
for i in range(n):
    r=int(input("Enter roll number: "))
    name=input("Enter name: ")
    D[r]=name
print("Student Dictionary:",D)
