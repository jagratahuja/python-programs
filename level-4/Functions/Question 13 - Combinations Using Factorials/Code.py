# Program ID: Question 13
# Exercise Type: Combinations Using Factorials
# Tasks Included:
# - Task 1: Calculate nCr with a separate factorial function and check whether r exceeds n

# Original code starts below

# Program to calculate nCr using a separate factorial function

def factorial(num):
    fact = 1
    for i in range(1, num + 1):
        fact = fact * i
    return fact

def ncr(n, r):
    result = factorial(n) // (factorial(r) * factorial(n - r))
    return result

n = int(input("Enter the value of n: "))
r = int(input("Enter the value of r: "))

if r > n:
    print("Invalid input: r cannot be greater than n.")
else:
    result = ncr(n, r)
    print("nCr(" + str(n) + ", " + str(r) + ") =", result)
