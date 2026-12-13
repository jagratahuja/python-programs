# Program ID: G301
# Exercise Type: PROGRAM
# Tasks Included:
# - Task 1: Use helpers to select a colour and draw a firework
# - Task 3: Repeat the firework at varying positions

# Original code starts below

''' Task 1: '''
print()
print("***** Task 1: *****")

import turtle
import random
def colored():
  turtle.colormode(255)
  r=random.randint(0,255)
  g=random.randint(0,255)
  b=random.randint(0,255)
  turtle.color(r,g,b)
  
def firework():
 colored()
 for i in range(36):
  turtle.forward(100)
  turtle.backward(100)
  turtle.left(10)

''' Task 3: '''
print()
print("***** Task 3: *****")
for i in range(0,15):
  x=random.randint(-200,200)
  y=random.randint(-200,200)
  turtle.penup()
  turtle.goto(x,y)
  turtle.pendown()
  firework()

