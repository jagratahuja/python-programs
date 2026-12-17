# Program ID: Question 27
# Exercise Type: Name and Type Errors
# Tasks Included:
# - Task 1: Demonstrate how to catch an undefined name and incompatible operand types

# Original code starts below

# Program to handle NameError and TypeError using exception handling

# Demonstrating NameError
print("--- NameError Handling ---")
try:
    print(undefined_variable)
except NameError:
    print("Error: The variable is not defined (NameError)!")

# Demonstrating TypeError
print("\n--- TypeError Handling ---")
try:
    result = "hello" + 5
except TypeError:
    print("Error: Cannot concatenate a string with an integer (TypeError)!")

# Combined demonstration with user input
print("\n--- Combined Demonstration ---")
try:
    num = int(input("Enter a number: "))
    result = "The number is: " + num
except NameError:
    print("Error: A variable is not defined (NameError)!")
except TypeError:
    print("Error: Incompatible types used in an operation (TypeError)!")
    print("Correct usage: 'The number is: ' +", str(num))
