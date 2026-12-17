# Program ID: Question 15
# Exercise Type: Sum of Digits
# Tasks Included:
# - Task 1: Extract the digits of an integer and return their sum

# Original code starts below

# Program using a user-defined function to calculate the sum of the digits of a given number

def sum_of_digits(num):
    total = 0
    num = abs(num)
    while num > 0:
        digit = num % 10
        total = total + digit
        num = num // 10
    return total

n = int(input("Enter a number: "))
result = sum_of_digits(n)
print("Sum of digits of", n, "is", result)
