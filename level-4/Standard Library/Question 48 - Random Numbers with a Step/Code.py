# Program ID: Question 48
# Exercise Type: Random Numbers with a Step
# Tasks Included:
# - Task 1: Generate five random values from a stepped range

# Original code starts below

import random
start=int(input("Enter start value: "))
stop=int(input("Enter stop value: "))
step=int(input("Enter step value: "))
print("Random numbers:")
for i in range(5):
    print(random.randrange(start,stop,step))
