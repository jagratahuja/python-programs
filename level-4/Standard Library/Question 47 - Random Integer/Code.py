# Program ID: Question 47
# Exercise Type: Random Integer
# Tasks Included:
# - Task 1: Draw one integer from an inclusive interval

# Original code starts below

import random
a=int(input("Enter start value: "))
b=int(input("Enter stop value: "))
r=random.randint(a,b)
print("Random number:",r)
