# Program ID: Question 01
# Exercise Type: Basic Arithmetic
# Tasks Included:
# - Task 1: Read two numbers and display their sum, difference, product and quotient, handling a zero divisor

# Original code starts below

# Program to input two numbers and display their sum, difference, product and quotient

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

print("Sum =", num1 + num2)
print("Difference =", num1 - num2)
print("Product =", num1 * num2)

if num2 != 0:
    print("Quotient =", num1 / num2)
else:
    print("Quotient: Cannot divide by zero")
