# Program ID: G203
# Exercise Type: Robot in Action
# Tasks Included:
# - Task 1: Plan the robot's face and neck
# - Task 2: Add the body
# - Task 3: Draw both arms
# - Task 4: Draw legs
# - Task 5: Include eyes in the combined robot drawing

# Original code starts below

# Mr.Turtle has been given a task by the “Turtle Innovation” team to create a simple robot using Python
# The specifications given split as follows:
# Task 1: Robot’s Face and Neck
# Task 2: Robot’s Body
# Task 3: Robots’s Arms
# Task 4: Robot’s Legs
# Task 5: Robot’s Eyes
# Ready to get started

''' Task 1: Robot’s Face and Neck '''
print("***** Task 1: *****")
print()
# The first task that you have to start with is creating the face and neck of the robot.
# Mr. Turtle has provided three hints to help you get started:
# - The face should be a square
# - The neck has to be a rectangle
# You can use the for loop to make your code efficient. In addition you need to:
# - Set the background colour to “light grey”
# - Set the pen size to 4
# - Set the turtle shape to “turtle”
import turtle
turtle.penup()
turtle.goto(0,50)
turtle.pendown()
turtle.bgcolor("light grey")
turtle.pensize(4)
turtle.shape("turtle")
for r in range(4):
  turtle.forward(50)
  turtle.left(90)
turtle.forward(32)
turtle.right(90)
for m in range(3):
  turtle.forward(15)
  turtle.right(90)

''' Task 2: Robot’s Body '''
print("***** Task 2: *****")
print()
# Mr. Turtle now wants you to create the body of the robot.
# It has to be rectangular
turtle.penup()
turtle.goto(-25,35)
turtle.pendown()
for t in range(2):
  turtle.forward(100)
  turtle.right(90)
  turtle.forward(80)
  turtle.right(90)

''' Task 3: Robot’s Arm '''
print("***** Task 3: *****")
print()
# Mr. Turtle is very happy with the way the Robot is shaping up.
# He now wants you to create the arms of the Robot using rectangles
turtle.setheading(180)
for l in range(2):
  turtle.forward(45)
  turtle.left(90)
  turtle.forward(15)
  turtle.left(90)
turtle.penup()
turtle.goto(75,35)
turtle.left(180)
for f in range(2):
  turtle.pendown()
  turtle.forward(45)
  turtle.right(90)
  turtle.forward(15)
  turtle.right(90)


''' Task 4: Robot’s Legs '''
print("***** Task 4: *****")
print()
# Your next task is to create the legs.
# Mr. Turtle again wants you to create the legs as rectangular blocks.
turtle.penup()
turtle.goto(75,-45)
turtle.setheading(270)
turtle.pendown()
for c in range(2):
  turtle.forward(50)
  turtle.right(90)
  turtle.forward(20)
  turtle.right(90)
turtle.penup()
turtle.goto(-5,-45)
for b in range(2):
  turtle.pendown()
  turtle.forward(50)
  turtle.right(90)
  turtle.forward(20)
  turtle.right(90)




''' Task 5: Robot’s Eyes '''
print("***** Task 5: *****")
print()
# You now need to add two circular eyes to the Robot.
turtle.penup()
turtle.goto(10,80)
for i in range(2):
  turtle.left(90)
  turtle.pendown()
  turtle.circle(2)
  turtle.penup()
  turtle.forward(32)
turtle.hideturtle()
  

''' Brilliant!! You have created a lovely robot and now we are all set to get it moving!! '''