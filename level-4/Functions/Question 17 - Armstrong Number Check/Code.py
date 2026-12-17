# Program ID: Question 17
# Exercise Type: Armstrong Number Check
# Tasks Included:
# - Task 1: Compare a nonnegative integer with the sum of its digits raised to the number of digits

# Original code starts below

# Program using a user-defined function to check whether a given number is an Armstrong number
# An Armstrong number is equal to the sum of its digits, each raised to the power of
# the total number of digits

def is_armstrong(num):
    digits = str(num)
    n = len(digits)
    total = 0
    for d in digits:
        total = total + int(d) ** n
    if total == num:
        return True
    else:
        return False

n = int(input("Enter a number: "))

if is_armstrong(n):
    print(n, "is an Armstrong number.")
else:
    print(n, "is not an Armstrong number.")
