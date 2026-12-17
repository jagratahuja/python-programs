# Program ID: Question 07
# Exercise Type: Product and Difference
# Tasks Included:
# - Task 1: Pass two numbers to a function that displays their product and difference

# Original code starts below

# Program using a function that accepts two numbers and displays their product and difference

def product_difference(a, b):
    print("Product =", a * b)
    print("Difference =", a - b)

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

product_difference(num1, num2)
