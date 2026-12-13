# Program ID: G202
# Exercise Type: Random Numbers
# Tasks Included:
# - Task 1: Compare a guess with a random number
# - Task 2: Choose characters from strings and construct a sample password
# - Task 3: Calculate a circle's area and circumference from a generated radius

# Original code starts below

''' Task 1: '''
print()
print("***** Task 1: *****")

import random
num=int(input("Guess a number between 0 and 10: "))
if num==random.randrange(0, 11):
 print("You guessed the right number")
else:
 print("Sorry! Better luck next time")


''' Task 2: '''
print()
print("***** Task 2: *****")

y="pythonisfuN"
val=random.choice(y)
print(val)

import random
passw=""
x="welcome"
y="CODING"
z="123456"
for i in range(3):  passw=passw+random.choice(x)+random.choice(y)+random.choice(z)
print(passw)

''' Task 3: '''
print()
print("***** Task 3: *****")
rand=random.randrange(11,15,1)
print(rand)
print(3.14*rand*rand,"is your area.")
print(2*3.14*rand,"is your circumference")
