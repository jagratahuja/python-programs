# Program ID: G203
# Exercise Type: SnowStorm
# Tasks Included:
# - Task 1: Draw a snowflake from repeated arms
# - Task 2: Draw a snowstorm using random positions and colours

# Original code starts below

# Uncomment the statements below and click Run.

import turtle
import random
turtle.shape("turtle")
turtle.speed(10)
turtle.bgcolor("turquoise")
# Function to create V-shape
def vshape(size):
   turtle.right(25)
   turtle.forward(size)
   turtle.backward(size)
   turtle.left(50)
   turtle.forward(size)
   turtle.backward(size)
   turtle.right(25)
# Function to create snowflake arm
def snowflakeArm(size):
   for x in range(0,4):
       turtle.forward(size)
       vshape(size)
   turtle.backward(size*4)
# Function to create snowflake
def snowflake(size):
   turtle.color("white")
   for x in range(0,6):
       snowflakeArm(size)
       turtle.right(60)  
# Creating the snowstorm
for i in range(0,10):
   size= random.randint(3,10)
   x=random.randint(-200,200)
   y=random.randint(-200,200)
   turtle.penup()
   turtle.goto(x,y)
   turtle.pendown()
   snowflake(size)
   turtle.penup()
   turtle.goto(x+50,y+50)
   turtle.pendown()
   turtle.begin_fill()
   turtle.circle(5)
   turtle.end_fill()
snowflake(size)

# What did you observe? 
# Can you tell me what each of the functions does?
# In the Turtle Graphics lesson, you have created snowflakes.
# Here we are generating multiple snowflakes and snowballs using function.


''' Task 2: Colourful Snowstorm '''
print("***** Task 2: *****")
print()
# Modify the snowstorm program to 
# - Change the background color
# - Generate colourful snowflakes and snowballs.
# Hint: Create a function to generate random r,g,b values 

import turtle
import random
turtle.clearscreen()
turtle.shape("turtle")
turtle.speed(10)
turtle.bgcolor("lightgray")
turtle.colormode(255)
 
def randomcolors():
 return random.randint(0,255)
 
# Function to create V-shape
def vvshape(size):
   turtle.right(25)
   turtle.forward(size)
   turtle.backward(size)
   turtle.left(50)
   turtle.forward(size)
   turtle.backward(size)
   turtle.right(25)
# Function to create snowflake arm
def ssnowflakeArm(size):
   for x in range(0,4):
       turtle.forward(size)
       vvshape(size)
   turtle.backward(size*4)
 
# Function to create snowflake
def snowflake(size):
   r=randomcolors()
   g=randomcolors()
   b=randomcolors()
   turtle.color(r,g,b)
   for x in range(0,6):
       ssnowflakeArm(size)
       turtle.right(60)
    
# Creating the snowstorm
for i in range(0,20):
   size= random.randint(3,10)
   x=random.randint(-200,200)
   y=random.randint(-200,200)
   turtle.penup()
   turtle.goto(x,y)
   turtle.pendown()
   snowflake(size)
   turtle.penup()
   turtle.goto(x+50,y+50)
   turtle.pendown()
   r=randomcolors()
   g=randomcolors()
   b=randomcolors()
   turtle.color(r,g,b)
   turtle.begin_fill()
   turtle.circle(5)
   turtle.end_fill()
snowflake(size)


''' Wow!! That was a beautiful, colorful snowstorm. '''