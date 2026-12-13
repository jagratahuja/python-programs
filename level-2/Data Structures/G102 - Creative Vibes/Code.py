# Program ID: G102
# Exercise Type: Creative Vibes
# Tasks Included:
# - Task 1: Generate a randomly coloured drawing
# - Task 2: Set up a bullseye drawing
# - Task 3: Draw the arrow to show its path
# - Task 4: Complete the bullseye exercise and try a second design

# Original code starts below

# Do you remember creating the rosette in Module 1?
# Let's try using it with tuples.

''' Task 1: Random Designs '''
print("****** Task 1: ******")
print()
# Uncomment the statements below and click Run

import turtle
import random
turtle.speed(0.1)
clr=("red","blue","lightgreen","turquoise","orange","yellow","pink","green","sky blue","purple")
turtle.clearscreen()
turtle.bgcolor("black")
turtle.shape("turtle")
turtle.pensize(4)
# Create function to generate design
def randomdesign():
 for x in range(30):
   z=random.randint(-150,150)
   j=random.randint(-150,150)
   turtle.penup()
   turtle.goto(z,j)
   turtle.pendown()
   turtle.color(random.choice(clr))
   turtle.begin_fill()
   for i in range(4):
     turtle.circle(10)
     turtle.left(90)
   turtle.end_fill()
#Call the function
#randomdesign()

# What did you observe? 
# Can you identify the tuple and how it has been used in the program?  
# Add some more colors to the tuple and check out how the rosette renders.

''' Task 2:  BullsEye '''
print("****** Task 2: ******")
print()
# Have you played the Dart game?
# The game is all about precision.
# Once you hit the center circle, we say you hit the “BullsEye”.
# Ready to create the “BullsEye” game.
# Here are the key tasks :
# - Task 1: Create a tuple of colors
# - Task 2: Write a function to create the dart board [Hint: Draw concentric circles using Turtle graphics]
# - Task 3: Write a function that creates the arrow and hits the centre circle.
# Note: You can either get the function to hit the bulls eye by setting the coordinates to (0,0) or use a random function to generate coordinates
# - Task 4: Display a message "Bulls Eye", once the arrow hits the centre circle. 
#   Hint: Use the turtle.write() function to display messages on the screen.
#   For example: turtle.write('Python',font=('Courier', 30, 'italic'))
y=0
for i in range(10,1,-1):
  turtle.color(clr[y])
  turtle.penup()
  turtle.goto(0,-10*i)
  turtle.pendown()
  turtle.begin_fill()
  turtle.circle(10*i)
  turtle.end_fill()
  y=y+1
turtle.penup()
turtle.goto(120,30)
turtle.pencolor("grey")
turtle.pensize(4)
turtle.pendown()
turtle.speed(10)
turtle.goto(0,0)
for i in range(3):
  turtle.left(120)
  turtle.forward(7)


''' Task 3: Where is your creative hat? '''
print("****** Task 3: ******")
print()
turtle.clearscreen()
turtle.bgcolor("black")
turtle.shape("turtle")
turtle.pensize(2)
for i in range(72):
  turtle.pendown()
  turtle.color(random.choice(clr))
  turtle.circle(10+2*i)
  turtle.left(10)

# Time to get creative!
# Create an animation using tuples and turtle graphic

''' Fantastic!! Your bullseye game and creative design are awesome. '''