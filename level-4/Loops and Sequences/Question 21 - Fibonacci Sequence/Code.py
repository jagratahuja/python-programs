# Program ID: Question 21
# Exercise Type: Fibonacci Sequence
# Tasks Included:
# - Task 1: Generate successive terms by adding the previous two values

# Original code starts below

n=int(input("Enter number of terms: "))
a=0
b=1
for i in range(n):
    print(a)
    c=a+b
    a=b
    b=c
