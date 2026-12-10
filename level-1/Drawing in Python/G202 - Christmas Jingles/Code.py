# Program ID: G202
# Exercise Type: Christmas Jingles
# Tasks Included:
# - Task 1: Review a commented snowflake made from V-shaped arms
# - Task 2: Build a Christmas tree and add decorations
# - Task 3: Review the empty third exercise marker
# - Task 4: Draw a curved shape and choose its colours from a menu

# Original code starts below

''' Task 1: '''
print()
print("***** Task 1: *****")
'''
import turtle
t = turtle.Turtle()
t.shape("turtle")
t.pensize(4)
t.pencolor("turquoise")
#snowflake with 6 arms
for y in range(0,6):
 #creating 4 V-shape in each arm of snowflake
 for x in range(0,4):
    t.left(25)
    t.forward(50)
    t.backward(50)
    t.right(50)
    t.forward(50)
    t.backward(50)
    t.left(25)
    t.forward(30)
    
    
 #write the code within this for loop to create the V shape

 t.backward(120)
 t.right(60)
'''

''' Task 2: '''
print()
print("***** Task 2: *****")

import turtle
turtle.clearscreen()
t = turtle.Turtle()
turtle.bgcolor("turquoise")
t.shape("turtle")
t.pensize(1)
t.penup()
t.pencolor("green")
t.hideturtle()
t.goto(-100, -100)
t.pendown()
t.fillcolor("green")
for i in range(3):
    t.begin_fill()
    t.setheading(0)
    t.forward(170)
    t.left(120)
    t.forward(170)
    t.left(120)
    t.forward(170)
    t.end_fill()
    t.penup()
    t.setheading(90)
    t.forward(80)
    t.pendown()
r = turtle.Turtle()
r.penup()
r.hideturtle()
r.goto(-30, -100)
r.setheading(180)
r.fillcolor("brown")
r.shape("turtle")
r.pensize(1)
r.pencolor("red")
r.begin_fill()
r.forward(30)
r.left(90)
r.forward(100)
r.left(90)
r.forward(86)
r.left(90)
r.forward(100)
r.end_fill()
m = turtle.Turtle()
m.penup()
m.shape("turtle")
m.fillcolor("yellow")
m.pencolor("yellow")
m.goto(-47, -80)
m.hideturtle()
for x in range(3):
    m.begin_fill()
    m.pendown()
    m.circle(17)
    m.end_fill()
    m.penup()
    m.setheading(87)
    m.forward(85)
n = turtle.Turtle()
n.penup()
n.goto(39, -60)
n.hideturtle()
n.pencolor("red")
n.fillcolor("red")
n.shape("turtle")
for y in range(3):
    n.begin_fill()
    n.pendown()
    n.left(180)
    n.circle(17)
    n.end_fill()
    n.penup()
    n.setheading(93)
    n.forward(75)

''' Task 3: '''
print()
print("***** Task 3: *****")


''' Task 4: '''
print()
print("***** Task 4: *****")

import turtle
turtle.clearscreen()
turtle.shape("turtle")
turtle.pensize(4)
turtle.left(90)
turtle.circle(50,180)
import turtle
turtle.clearscreen()
turtle.bgcolor("light grey")
t = turtle.Turtle()
t.shape("turtle")
t.pensize(4)
t.left(90)
col=""
x=2
while col!="5":
  col=input("Please select the colour:\n1.Purple\n2.Green\n3.Red\n4.Yellow\n5.Exit")
  if col=="1":
    t.pencolor("purple")
  elif col=="2":
    t.pencolor("green")
  elif col=="3":
    t.pencolor("red")
  elif col=="4":
    t.pencolor("yellow")
  else:
    break
  t.circle(15*x,180)
  t.penup()
  t.left(180)
  t.goto(15*x,0)
  x=x+2
  t.pendown()
  ## write the code for creating the semi-circle