# Program ID: G403
# Exercise Type: Kaleido Spiral
# Tasks Included:
# - Task 1: Outline a spiral pattern
# - Task 2: Draw a spiral with changing lines and colours

# Original code starts below

# Let's make a  kaleidoscope.
# What is a kaleidoscope?
# A kaleidoscope is a toy consisting of a tube containing mirrors and pieces of coloured glass or paper, whose reflections produce changing patterns when the tube is rotated.
# Similarly, let's create a kaleido spiral of brightly coloured and continuously changing circular patterns.

'''Task 1:  Algorithm'''
print("***** Task 1: *****")
print()
# In this task, you need to write an algorithm to create a spiral pattern, using a looping technique.
# Remember that each time the circle is drawn, the program needs to increase the parameters of the circle drawing code.
# Each time a new circle is drawn the color needs to change. 
# Note: Write the algorithm as comments 
'''
enter the basics of turtle

color mode

set an angle with increasing 10 or 5 degrees

set the circumference for the circle with big as 5 pixels each

then random color also needs to be choosen
'''
'''Task 2:  Kaleido Spiral'''
print("***** Task 2: *****")
print()
#Based on the algorithm you have written in task 1, write the code for the program.
import turtle
import random
turtle.shape("turtle")
turtle.pensize(3)
turtle.speed(100)
turtle.colormode(255)
x=1
for i in range(100):
  r=random.randint(0,255)
  g=random.randint(0,255)
  b=random.randint(0,255)
  turtle.pencolor(r,g,b)
  turtle.forward(1+x)
  turtle.right(x+1)
  turtle.circle(x+5)
  x=x+1

'''Awesome!! Your Kaleido Spiral looks brilliant!! Kudos!'''




