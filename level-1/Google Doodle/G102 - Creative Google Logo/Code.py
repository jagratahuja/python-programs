# Program ID: G102
# Exercise Type: Creative Google Logo
# Tasks Included:
# - Task 1: Repeat selected words in varying colours and positions to make a doodle

# Original code starts below

''' Task 1: '''
print()
print("***** Task 1: *****")
print()
import turtle
import random
colors=["red","green","yellow","blue"]
names=["Jagrat","School","Google"]
wn=turtle.Screen()
wn.bgcolor("black")
t=turtle.Turtle()

x=0
for i in range(50):
  t.color(random.choice(colors))
  t.penup()
  t.forward(5*i)
  t.write(names[x],font=("Arial",i,"bold"))
  t.right(360/len(names)+2)
  x=x+1
  if x>2:
   x=0