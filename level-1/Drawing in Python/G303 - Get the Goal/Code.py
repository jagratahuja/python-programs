# Program ID: G303
# Exercise Type: Get the Goal
# Tasks Included:
# - Task 1: Paint the playing field
# - Task 2: Draw markings and the goal
# - Task 3: Move a ball during a repeatable goal attempt

# Original code starts below

''' Task 1: '''
print()
print("***** Task 1: *****")
import turtle
turtle.pencolor("green")
turtle.speed(2)
turtle.penup()
turtle.left(90)
turtle.forward(100)
turtle.left(270)
turtle.pendown()
turtle.fillcolor("green")
turtle.begin_fill()
for i in range(4):
  turtle.right(90)
  turtle.forward(200)
turtle.end_fill()
''' Task 2: '''
print()
print("***** Task 2: *****")
turtle.backward(125)
turtle.pencolor("white")
turtle.left(180)
for i in range(2):
 turtle.left(90)
 turtle.forward(30)
 turtle.left(90)
 turtle.forward(50)


''' Task 3: '''
print()
print("***** Task 3: *****")
import random
turtle.penup()
turtle.left(180)
turtle.forward(25)
turtle.right(90)
turtle.forward(200)
turtle.left(180)
turtle.shape("circle")
choice=""
while choice!="1":
  angle=random.randint(-10,10)
  choice=input("Do you want to thorw the ball, Press enter to throw the ball, 1 to exit")
  if choice=="":
    turtle.left(angle) 
    turtle.forward(200)
    turtle.backward(200)
    turtle.right(angle)
  elif choice=="1":
    break
  else:
    print("Try Again!!")