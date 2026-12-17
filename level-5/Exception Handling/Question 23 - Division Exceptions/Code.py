# Program ID: Question 23
# Exercise Type: Division Exceptions
# Tasks Included:
# - Task 1: Handle invalid numbers and a zero divisor separately when dividing two inputs

# Original code starts below

# Program that handles both ValueError and ZeroDivisionError while performing division

try:
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
    result = num1 / num2
except ValueError:
    print("Error: Please enter valid numeric values!")
except ZeroDivisionError:
    print("Error: Division by zero is not allowed!")
else:
    print("Result of division:", result)
