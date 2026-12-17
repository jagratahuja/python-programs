# Program ID: Question 08
# Exercise Type: Factorial
# Tasks Included:
# - Task 1: Calculate and print a factorial inside a function with no parameters or return statement

# Original code starts below

# Program to define a function without parameters and without a return statement
# to calculate and display the factorial of a number

def factorial():
    num = int(input("Enter a number: "))
    fact = 1
    for i in range(1, num + 1):
        fact = fact * i
    print("Factorial of", num, "is", fact)

factorial()
