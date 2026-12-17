# Program ID: Question 17
# Exercise Type: Multiplication Table
# Tasks Included:
# - Task 1: Generate the first ten rows of a multiplication table

# Original code starts below

n=int(input("Enter a number: "))
for i in range(1,11):
    print(n,"x",i,"=",n*i)
