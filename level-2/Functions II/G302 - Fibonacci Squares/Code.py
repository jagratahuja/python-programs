# Program ID: G302
# Exercise Type: Fibonacci Squares
# Tasks Included:
# - Task 1: Generate Fibonacci lengths and use them to draw squares

# Original code starts below

import turtle

prev = 0
curr = 1
fibonacci = 1
sas = input("How many Squares do you want?")
for i in range(int(sas)):
    print(str(i) + ", " + str(fibonacci))
    turtle.color("yellow")
    for f in range(6):
        turtle.forward(3 * fibonacci)
        if f < 5:
            turtle.right(90)
    fibonacci = curr + prev
    prev = curr
    curr = fibonacci
