# Program ID: Question 09
# Exercise Type: Sum of Natural Numbers
# Tasks Included:
# - Task 1: Use a function to add the integers from 1 through n and display the sum

# Original code starts below

# Program using a user-defined function to calculate the sum of the first n natural numbers

def sum_natural(n):
    total = 0
    for i in range(1, n + 1):
        total = total + i
    print("Sum of the first", n, "natural numbers is", total)

n = int(input("Enter the value of n: "))
sum_natural(n)
