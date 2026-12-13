# Program ID: G103
# Exercise Type: FuncAnimation
# Tasks Included:
# - Task 1: Set up the canvas and draw a pattern with changing sizes
# - Task 2: Produce a second pattern with different loop settings

# Original code starts below

''' Task 1: '''
print()
print("***** Task 1: *****")

import turtle
import random
def setturtle():
 turtle.clearscreen()
 turtle.bgcolor("black")
 turtle.colormode(255)
 turtle.shape("turtle")
 turtle.colormode(255)
def randomcolors():
 return random.randint(0,255)

#Spiralling squares
setturtle()
t = turtle.Turtle()
t.pensize(4)
t.goto(-50,50)
side = 200
for i in range(48):
 r=randomcolors()
 g=randomcolors()
 b=randomcolors()
 t.pencolor(r,g,b)
 t.forward(side)
 t.right(90)
 side = side - 4


''' Task 2: '''
print()
print("***** Task 2: *****")
setturtle()
t = turtle.Turtle()
t.pensize(4)
t.goto(-50,50)
side = 10
for i in range(240):
 r=randomcolors()
 g=randomcolors()
 b=randomcolors()
 t.pencolor(r,g,b)
 t.forward(side)
 t.right(91)
 side = side+1
