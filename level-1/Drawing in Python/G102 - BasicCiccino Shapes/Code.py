# Program ID: G102
# Exercise Type: BasicCiccino Shapes
# Tasks Included:
# - Task 1: Draw a square
# - Task 2: Draw a rectangle
# - Task 3: Draw a circle
# - Task 4: Draw a triangle
# - Task 5: Draw a shape using a sequence of turns and lengths

# Original code starts below

''' Task 1: '''
print()
print("***** Task 1: *****")

import turtle
turtle.shape("turtle")
turtle.color("aquamarine")
turtle.pensize(4)
turtle.pendown()
for i in range(4):
  turtle.forward(100)
  turtle.left(90)


''' Task 2: '''
print()
print("***** Task 2: *****")

import turtle
turtle.clearscreen()
turtle.shape("turtle")
turtle.color("red")
turtle.bgcolor("cyan")
turtle.pensize(4)
turtle.pendown()
for i in range(2):
  turtle.forward(100)
  turtle.left(90)
  turtle.forward(50)
  turtle.left(90)


''' Task 3: '''
print()
print("***** Task 3: *****")
turtle.clearscreen()
turtle.circle(60)

''' Task 4: '''
print()
print("***** Task 4: *****")

import turtle
turtle.clearscreen()
turtle.shape("turtle")
turtle.color("black")
turtle.bgcolor("cyan")
turtle.pensize(5)
turtle.goto(-40,0)
turtle.pendown()
for i in range(3):
  turtle.forward(100)
  turtle.left(120)


''' Task 5: '''
print()
print("***** Task 5: *****")
turtle.clearscreen()
turtle.right(90)
turtle.forward(100)
turtle.left(90)
turtle.forward(75)
turtle.left(145)
turtle.forward(125)