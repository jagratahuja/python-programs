# Program ID: G302
# Exercise Type: Lakefront Fireworks
# Tasks Included:
# - Task 1: Set up the night sky
# - Task 2: Draw the lakefront with circles
# - Task 3: Draw the moon
# - Task 4: Draw randomly positioned fireworks

# Original code starts below

import random
import turtle


def turtle_basics():
    """This is the functions for the basics of turtle"""
    turtle.shape("turtle")
    turtle.pencolor("cyan")
    turtle.bgcolor("black")


def random_location():
    """This is the function for a random location in the above"""
    x = random.randint(-200, 200)
    y = random.randint(0, 200)
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()

def fireworks():
    """This is the function to create fireworks with different colors"""
    for i in range(30):
        random_location()
        r=random.randint(0,255)
        g=random.randint(0,255)
        b=random.randint(0,255)
        turtle.color(r,g,b)
        for t in range(36):
            turtle.forward(30)
            turtle.backward(30)
            turtle.right(10)
def moon():
 turtle.penup()
 turtle.goto(-10,150)
 turtle.left(75)
 turtle.color("white")
 turtle.begin_fill()
 turtle.circle(20)
 turtle.end_fill()
 turtle.penup()
 turtle.hideturtle()
def drawcircle():
 turtle.pendown()
 turtle.begin_fill()
 turtle.circle(70)
 turtle.end_fill()
  
# You have deciphered the algorithm for creating lakefront fireworks.
# Let's now create the program.

''' Task 1:  Set the background '''
print("***** Task 1: *****")
print()
# Using turtle graphics function set the:
#  - Background color to black
#  - Speed to 100 [Hint: Use the speed() function. For example turtle.speed(10)]
#  - Colormode to 255

import turtle
turtle.bgcolor("black")
turtle.colormode(255)
turtle.speed(100)

''' Task 2:  Lakefront '''
print("***** Task 2: *****")
print()
# Create the lakefront using user-defined functions and turtle graphics.
# Hint: One way to create the lakefront is using multiples circle using turtle graphics
y=-250
for x in range(1,20):
 turtle.color("turquoise")
 turtle.penup()
 turtle.goto(y,-220)
 drawcircle()
 y=y+70


''' Task 3:  Moon '''
print("***** Task 3: *****")
print()
# Create the  moon over the lakefront.
# Hint: Use the circle function in turtle graphics to create a half-circle.
#Call the function
moon()


''' Task 4:  Fireworks '''
print("***** Task 4: *****")
print()
# Use your creativity to create random fireworks across the sky.
fireworks()

''' Awesome!! The firework on the lakefront looks so real.Great work!! '''