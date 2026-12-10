# Program ID: G101
# Exercise Type: Animated Google Logo
# Tasks Included:
# - Task 1: Draw a logo using coloured lines and arcs
# - Task 2: Experiment with randomly coloured creative variations

# Original code starts below

# Can you open a new tab in your browser and type: https://www.google.com/
# What do you observe? Do you see the Google logo? [Wait for the student to respond]
# Are you ready to design a creative Google Logo ?
# Let's get started.


''' Task 1: Create the Google Logo'''
print("***** Task 1: *****")
print()
# Write a program to create the Google logo using the Google colors (i.e. red, blue, yellow and green)
# The code for the alphabet “G” has been done for you. Uncomment and complete the rest.

import turtle
turtle.bgcolor("black")
t = turtle.Turtle()
t.penup()
t.goto(-70,0)
t.pensize(12)
t.left(180)
t.pendown()
t.pencolor("blue")
t.circle(50,180)
t.left(90)
t.forward(25)
t.left(90)
t.forward(7)
 
# Create O
t.penup()
t.right(180)
t.goto(-30,-100)
t.pendown()
t.pencolor("red")
t.circle(20)
t.penup()
t.goto(30,-100)
t.pendown()
t.pencolor("yellow")
t.circle(20)
 
# Create g
t.penup()
t.goto(90,-100)
t.pendown()
t.pencolor("blue")
t.circle(20)
t.penup()
t.forward(14.5)
t.right(90)
t.pendown()
t.forward(30)
t.right(180)
t.circle(12,360)
t.left(180)
#Create L
t.penup()
t.goto(130,-100)
t.pendown()
t.pencolor("green")
t.left(180)
t.forward(100)
# Create e
t.penup()
t.goto(170,-70)
t.left(90)
t.pendown()
t.pencolor("red")
t.circle(18,180)
t.penup()
t.goto(170,-70)
t.pendown()
t.forward(10)
t.right(90)
t.forward(17)
t.right(90)
t.forward(16)
t.hideturtle()

''' Task 2: Lets Get Creative'''
print("***** Task 2: *****")
print()
# To the logo you have designed in , add spiralling squares 
# [Hint: Use Turtle Graphics]
# Ensure that the :
#  - Background is set to black
#  - Turtle window is full screen [Hint: Use the screen() function. For example:
#    screen = turtle.Screen()
#    screen.setup(width = 1.0, height = 1.0)
# Hint: Here is a sample code to draw a single spiral. Use it in your program to draw random colorful spirals around the logo.
#import turtle
#t=turtle.Turtle()
#for m in range(50):
#      t.forward(m * 2)
#      t.left(91)

import random
import turtle
t = turtle.Turtle()
turtle.bgcolor("black")
colors = "red", "yellow", "blue", "green", "orange", "purple"
for n in range(50):
   t.pencolor(random.choice(colors))
   size = random.randint(10, 40)
   x = random.randint(-350, 350)
   y = random.randint(-300,350)   
   t.penup()
   t.goto(x, y)
   t.pendown()
   for i in range(size):
    t.forward(i * 2)
    t.left(91)




''' Excellent!!   You have done a great job!! '''