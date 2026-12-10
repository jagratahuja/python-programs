# Program ID: G103
# Exercise Type: BasicCiccino Drawing
# Tasks Included:
# - Task 1: Fill a circle
# - Task 2: Draw filled squares and rectangles
# - Task 3: Combine shapes to draw a house
# - Task 4: Draw a filled five-pointed star
# - Task 5: Draw five rings in different colours

# Original code starts below

# Mr.Turtle is impressed with your skills of creating the different shapes and now, wants to fill the shapes with colours.
# Are you excited?

''' Task 1: Let's fill the hollow circle '''
print("***** Task 1: *****")
print()
# Uncomment the statements below and click Run. Observe the output
import turtle
turtle.shape("turtle")
turtle.pensize(4)
turtle.pendown()
turtle.fillcolor("green")
turtle.begin_fill()
r =100
turtle.circle(r)
turtle.end_fill()
# In the program we have used the fillcolour ( ) function, along with the name of the colour.
# Next we call the begin_fill ( ) function and start drawing. 
# Then we call the end_fill ( ) function to fill the shape with the specified colour.

''' Task 2: Solid squares and rectangles '''
print("***** Task 2: *****")
print()
# Write a program to create a square and  a rectangle seperately. Fill it with the colour of your choice.
turtle.clearscreen()
turtle.shape("turtle")
turtle.pensize(3)
turtle.fillcolor("green")
turtle.begin_fill()
for i in range(2):
  turtle.forward(90)
  turtle.left(90)
turtle.end_fill()
turtle.clearscreen()
turtle.shape("turtle")
turtle.pensize(3)
turtle.fillcolor("green")
turtle.begin_fill()
for i in range(2):
  turtle.forward(90)
  turtle.left(90)
  turtle.forward(45)
  turtle.left(90)
turtle.end_fill()



''' Task 3: Building a House '''
print("***** Task 3: *****")
print()
# Mr. Turtle is ready with his next challenge where he wants you to create a house using only a square and a triangle.
# Are you ready to give it a try?
# Hint: Ensure that the base of the triangle and the side facing the top of the square are the same
turtle.clearscreen()
turtle.pensize(3)
turtle.speed(1)
turtle.bgcolor("lightblue")
turtle.shape("turtle")
turtle.fillcolor("yellow")
turtle.begin_fill()
turtle.forward(100)
turtle.left(90)
turtle.forward(100)
turtle.left(90)
turtle.forward(100)
turtle.left(90)
turtle.forward(100)
turtle.left(90)
turtle.end_fill()
turtle.penup()
turtle.left(90)
turtle.fillcolor("red")
turtle.begin_fill()
turtle.forward(100)
turtle.pendown()
turtle.right(30)
turtle.forward(100)
for i in range(2):
  turtle.right(120)
  turtle.forward(100)
turtle.hideturtle()
turtle.end_fill()
'''
Task 4: Twinkling Stars '''
print("***** Task 4: *****")
print()
# Mr.Turtle has a bonus challenge for you and he wants you  to create a star using two triangles. To begin with he wants you to call this turtle a star. You can do that by using the Turtle() function as follows:
#star = turtle.Turtle()
# The Turtle() function creates a new instance of turtle. Mr.Turtle has written the first few lines of code.  
# Uncomment the statements and complete the code.

import turtle
turtle.clearscreen()
star = turtle.Turtle()
star.shape("turtle")
star.color("Limegreen")
star.pensize(18)
star.begin_fill()
for i in range(5):
 star.forward(50)
 star.left(144)
 star.end_fill()
#star.forward(100) 
#star.left(120)
star.end_fill()

''' Task 5: Olympic Ring '''
print("***** Task 5: *****")
print()
# Write a program to create the olympic ring and impress Mr.Turtle with your skills

turtle.clearscreen()
turtle.shape("turtle")
turtle.color("black")
turtle.pensize(8)
turtle.circle(36)
turtle.penup()
turtle.forward(85)
turtle.pendown()
turtle.color("red")
turtle.circle(36)
turtle.penup()
turtle.backward(170)
turtle.pendown()
turtle.color("dodger blue")
turtle.circle(36)
turtle.penup()
turtle.forward(5)
turtle.pendown()
turtle.color("yellow")
turtle.right(90)
turtle.circle(36)
turtle.penup()
turtle.left(90)
turtle.forward(160)
turtle.left(90)
turtle.pendown()
turtle.color("lime")
turtle.circle(36)
'''
turtle.right(225)
turtle.forward(25)
turtle.left(45)
'''
''' Wow!! You came up with some really creative graphics/drawings. Way to go champ!! '''