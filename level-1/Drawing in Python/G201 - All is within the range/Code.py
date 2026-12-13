# Program ID: G201
# Exercise Type: All is within the range
# Tasks Included:
# - Task 1: Repeat a drawing action with range
# - Task 2: Draw four sides with repeated turns
# - Task 3: Use a loop to rotate a repeated drawing
# - Task 4: Change the side length across iterations
# - Task 5: Draw a filled shape using nine turns

# Original code starts below

''' Task 1: '''
print()
print("***** Task 1: *****")

import turtle
t = turtle.Turtle()
t.shape("turtle")
t.pensize(3)
t.pencolor("green")
for i in range(10):
 t.circle(10*i)

#Task 2:
print()
print("***** Task 2: *****")

turtle.clearscreen()
turtle.pensize(10)
turtle.color("blue")
for i in range(4):
  turtle.forward(100)
  turtle.right(90)

#Task 3:
print()
print("***** Task 3: *****")
turtle.speed(0.1)
turtle.clearscreen()
t = turtle.Turtle()
t.shape("turtle")
t.pensize(3)
t.pencolor("black")
for i in range(10):
  t.penup()
  t.goto(0,-10*i)
  t.pendown()
  t.circle(10*i)

#Task 4:
print()
print("***** Task 4: *****")
turtle.speed(0.1)
turtle.clearscreen()
turtle.shape("turtle")
turtle.pensize(3)
turtle.pencolor("black")
side=440
for classes in range(44):
  turtle.forward(side)
  side=side-10
  turtle.left(90)

''' Task 5: '''
print()
print("***** Task 5: *****")
import turtle
turtle.speed(0.1)
turtle.clearscreen()
turtle.shape("turtle")
turtle.pensize(3)
turtle.pencolor("black")
turtle.color("cyan")
turtle.begin_fill()
for i in range(9):
  turtle.circle(50)
  turtle.right(40)
turtle.end_fill()
turtle.hideturtle()