# Program ID: Question 12
# Exercise Type: Prime Number Check
# Tasks Included:
# - Task 1: Test divisibility in a function and report whether the input is prime

# Original code starts below

# Program using a function to check whether a given number is prime or not

def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, num):
        if num % i == 0:
            return False
    return True

n = int(input("Enter a number: "))

if is_prime(n):
    print(n, "is a prime number.")
else:
    print(n, "is not a prime number.")
