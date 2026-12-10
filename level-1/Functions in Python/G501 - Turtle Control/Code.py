# Program ID: G501
# Exercise Type: Turtle Control
# Tasks Included:
# - Task 1: Initialize a turtle and window
# - Task 2: Define movement functions
# - Task 3: Bind the arrow keys to movement
# - Task 4: Enable keyboard event listening

# Original code starts below

''' Task 1: '''
print("***** Task 1: *****")

import turtle                 #Step 1
wn=turtle.Screen()            #Step 2
first=turtle.Turtle() #Step 3
first.shape("arrow") #Step 4

''' Task 2: '''
print("***** Task 2: *****")

move_speed =20
turn_angle =90

#Functions for turtle movement

def forward():
 first.forward(move_speed)
def backward():
 first.backward(move_speed)
def right():
 first.right(turn_angle)
 first.forward(move_speed)
def left():
  first.left(turn_angle)
  first.forward(move_speed)
''' Task 3: '''
print("***** Task 3: *****")

wn.onkey(forward,"Up")
wn.onkey(backward,"Down")
wn.onkey(right,"Right")
wn.onkey(left,"Left")

''' Task 4: '''
print("***** Task 4: *****")
wn.listen()