# Program ID: G302
# Exercise Type: Starry Night
# Tasks Included:
# - Task 1: Set up a dark canvas and a five-pointed star
# - Task 2: Repeat stars to create a night scene

# Original code starts below

# Do you know what a galaxy is? [Wait for the student to answer]
# A galaxy is a huge collection of gas, dust, and billions of stars and their solar systems.
# Which is the galaxy that contains our Solar System? 
# The Milky Way is the galaxy that contains our Solar System.
# Imagine if you get to create a galaxy of stars using Turtle Graphics. Excited to try?
# Let's get started. 

'''Task 1: Five-pointed star'''
print("***** Task 1: *****")
print()
# To create a 5 pointed star, you need to set the angle for the star. 
# The angle of the star can be calculated as: 
# angle =180-(180/5).
# Also set the following: 
# Import the turtle library 
# - Set the background color “black” for the screen.
# - Set the turtle shape to "turtle"
# - Create a variable called point and assign a value of 5 to it. This variable will be used to create the 5 angled star.

import turtle
turtle.bgcolor("black")
turtle.shape("turtle")
angle=180-(180/5)


'''Task 2: Star Function'''
print("***** Task 2: ******")
print()
# Your next task is to create different coloured stars..
# To do so you need to use:
# - An if statement and the random module/package to set the pencolor 
# - A for loop to draw the five angled star. To draw the star you can 
# --  Use the turtle forward function and move 30 pixels forward.
# --  Turn right by the angle calculated in Task 1.
# - randint() function (available in the random module) to generate x and y coordinates
# Uncomment the statements, complete the code for the if statements.

import random
x=100
while x>=0:
 turtle.speed(50)
 turtle.penup()
 x=x-1
 turtle.goto(random.randint(-200,200),random.randint(-100,200))
 color=random.randint(1,5) 
 if color==1:
   turtle.pencolor("red")
 elif color==2:
   turtle.pencolor("lightblue")
 elif color==3:
   turtle.pencolor("cyan") 
 elif color==4:
   turtle.pencolor("yellow")  
 elif color==5:
   turtle.pencolor("orange")        
 for s in range(5):
   turtle.pendown()
   turtle.pensize(4)
   turtle.forward(30)
   turtle.right(angle)
 if x==1:
   question=input("Do you want to clear the screen(1)or draw more(2) or you want to stop(3)")
   if question=="1":
     print("Ok")
     turtle.clearscreen()
     turtle.bgcolor("black")
     turtle.shape("turtle")
     x=100
     continue
   elif question=="2":
     print("Ok, 100 more starts added")
     x=100
   else:
     break
 else:
    continue

'''Awesome!! Your screensaver looks amazing!!'''