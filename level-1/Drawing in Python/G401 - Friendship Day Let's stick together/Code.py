# Program ID: G401
# Exercise Type: Friendship Day Let's stick together
# Tasks Included:
# - Task 1: Draw the stick figure bodies
# - Task 2: Draw their legs
# - Task 3: Draw their arms
# - Task 4: Draw their heads

# Original code starts below

# Mr.Turtle has organized a competition for Friendship Day.
# You have decided to create three stick figures holding hands together.
# Steps are:
# - Draw the body
# - Draw the legs
# - Draw the arms
# - Draw the head
# Hint: To create three stick figures, use  a for loop 
# Mr.Turtle has created the for loop.
# Draw the parts of the stick figure
# Uncomment statements below and get started with your tasks:

import turtle
#setting up turtle
turtle.pensize(4)
turtle.shape("turtle")
turtle.penup()


'''Task 1:  Stickfigure’s body'''
print("***** Task 1: *****")
print()
#Within the for loop, write the code to draw the stick figure’s body.
# Set the below:
# - body colour to blue
# - length of the body to 100 (i.e. move the turtle forward by 100)

for i in (0,120,60):
 turtle.goto(i,0)
 turtle.color('blue')
 turtle.right(90)
 turtle.pendown()
 turtle.forward(100)
 turtle.penup()
 turtle.back(100)
 turtle.left(90)

 '''Task 2:  Stickfigure’s Legs'''
 print("***** Task 2: *****")
 print()
# Within the for loop, write the code to draw the stick figure’s legs.

 turtle.color('green')
 turtle.right(90)
 turtle.forward(100)
 turtle.right(45)
 turtle.pendown()
 turtle.forward(30)
 turtle.backward(30)
 turtle.left(90)
 turtle.forward(30)
 turtle.backward(30)
 turtle.right(45)
 turtle.penup()
 turtle.backward(100)
 turtle.left(90)

 '''Task 3: Stickfigure’s Arms'''
 print("***** Task 3: *****")
 print()
 # Within the for loop, write the code to draw the stick figure’s arms
# Ensure that you set the turtle colour to yellow. 
# Since the theme is “Friendship Day”, the arms of each of the stick figure must depict holding hands

 turtle.color('yellow')
 turtle.right(90)
 turtle.forward(30)
 turtle.left(90)
 turtle.pendown()
 turtle.forward(30)
 turtle.backward(30)
 turtle.left(180)
 turtle.forward(30)
 turtle.backward(30)
 turtle.left(90)
 turtle.penup()
 turtle.backward(30)
 turtle.left(90)
 '''Task 4: Stickfigure’s head'''
 print("***** Task 4: *****")
 print()
 # Within the for loop, write the code to draw the stick figure's head
# The head needs to be a circle with radius of 25 pixels
# Ensure that you set the turtle colour to purple
 turtle.color('purple')
 turtle.pendown()
 turtle.circle(25)
 turtle.penup()
 turtle.hideturtle()

'''Fantastic!! You did a great job in creating the stick figures.'''