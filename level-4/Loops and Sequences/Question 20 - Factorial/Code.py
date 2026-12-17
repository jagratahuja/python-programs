# Program ID: Question 20
# Exercise Type: Factorial
# Tasks Included:
# - Task 1: Multiply the integers from 1 through the input value

# Original code starts below

n=int(input("Enter a number: "))
fact=1
for i in range(1,n+1):
    fact=fact*i
print("The factorial of",n,"is:",fact)
