# Program ID: Question 21
# Exercise Type: Division by Zero
# Tasks Included:
# - Task 1: Divide two numbers and handle an attempt to divide by zero

# Original code starts below

# Program to input two numbers and handle ZeroDivisionError

try:
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
    result = num1 / num2
    print("Result of division:", result)
except ZeroDivisionError:
    print("Error: Division by zero is not allowed!")
