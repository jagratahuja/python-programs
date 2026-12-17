# Program ID: Question 10
# Exercise Type: Greatest of Three Numbers
# Tasks Included:
# - Task 1: Return the greatest of three numbers from a function and print the result

# Original code starts below

# Program using a user-defined function with parameters and a return statement
# to find the greatest of three numbers

def greatest(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
num3 = float(input("Enter the third number: "))

result = greatest(num1, num2, num3)
print("The greatest number is:", result)
