# Program ID: Question 22
# Exercise Type: Integer Input and Squares
# Tasks Included:
# - Task 1: Handle invalid integer input and display the square when conversion succeeds

# Original code starts below

# Program using try, except and else to input an integer and display its square

try:
    num = int(input("Enter an integer: "))
except ValueError:
    print("Error: Please enter a valid integer!")
else:
    square = num * num
    print("Square of", num, "is", square)
