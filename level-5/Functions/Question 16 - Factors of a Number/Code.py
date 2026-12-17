# Program ID: Question 16
# Exercise Type: Factors of a Number
# Tasks Included:
# - Task 1: Find and display all positive divisors of the entered positive integer

# Original code starts below

# Program using a user-defined function to find and display all the factors of a given number

def find_factors(num):
    print("Factors of", num, "are:")
    for i in range(1, num + 1):
        if num % i == 0:
            print(i, end="  ")
    print()

n = int(input("Enter a number: "))
find_factors(n)
