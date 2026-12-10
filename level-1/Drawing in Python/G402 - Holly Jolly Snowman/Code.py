# Program ID: G402
# Exercise Type: Holly Jolly Snowman
# Tasks Included:
# - Task 1: Build the snowman's body from circles
# - Task 2: Add eyes
# - Task 3: Draw the arms
# - Task 4: Add the hat
# - Task 5: Draw the snowball

# Original code starts below

# Mr.Turtle wants you to create a snowman for the Christmas party.
# Your program needs to handle the following tasks:
# - Draw three circles for the body
# - Draw the eyes
# - Draw the left arm
# - Draw the right arm
# - Draw the hat
# Uncomment statements below and get started with your tasks:
import turtle
t = turtle.Turtle()
t.pensize(4)
t.pencolor("black")

'''Task 1:  Snowman’s Body'''
print("***** Task 1: *****")
print()
# You need to draw three circles of varying radius, say, 30, 40, 60
# Ensure that the circles are filled with white colour.
#Circle 1
t.penup()
t.fillcolor("white")
t.goto(0,-40)
t.pendown()
t.begin_fill()
t.circle(30)
t.end_fill()
#Circle 2
t.penup()
t.fillcolor("white")
t.goto(0,-100)
t.pendown()
t.begin_fill()
t.circle(40)
t.end_fill()
#Circle 3
t.penup()
t.fillcolor("white")
t.goto(0,-200)
t.pendown()
t.begin_fill()
t.circle(60)
t.end_fill()


'''Task 2:  Snowman’s Eyes'''
print("***** Task 2: *****")
print()
# Draw two eyes of the snowman, filled with black colour
# Set the radius of the eyes as 2
#Draw the eyes
t.penup()
t.fillcolor("black")
t.goto(-10,-10)
t.pendown()
t.begin_fill()
t.circle(2)
t.end_fill()
 
t.penup()
t.fillcolor("black")
t.goto(10,-10)
t.pendown()
t.begin_fill()
t.circle(2)
t.end_fill()

'''Task 3: Snowman’s arms'''
print("***** Task 3: *****")
print()
# Draw the left and the right arm of the snowman.
#Draw left arm
t.penup()
t.goto(-15,-35)
t.pendown()
t.pensize(5)
t.goto(-75, -50)
#Draw right arm
t.penup()
t.goto(15,-35)
t.pendown()
t.pensize(5)
t.goto(75, -50)

'''Task 4: Snowman’s hat'''
print("***** Task 4: *****")
print()
# Draw the hat of the snowman.
# Ensure that the fill colour for the hat is black
#Draw hat
t.penup()
t.goto(-35, 8)
t.color("black")
t.pensize(6)
t.pendown()
t.goto(35, 8)
t.goto(30, 8)
t.fillcolor("black")
t.begin_fill()
t.left(90)
t.forward(15)
t.left(90)
t.forward(60)
t.left(90)
t.forward(15)
t.end_fill()


'''Task 5: Snowman Creating a Snowball'''
print("***** Task 5: *****")
print()
# Snowman is now all set to create a snowball, ready to throw
# To see Snowman in action, uncomment the statement below, and click Run.

t.penup()
t.pencolor("lightgrey")
t.fillcolor("lightgrey")
t.goto(75, -50)
t.pendown()
for y in range(1,10):
 t.hideturtle()
 t.begin_fill()
 t.circle(2+y)
 t.end_fill()
t.penup()


'''Awesome!! Your snowman looks real and ready to be used for Christmas!! Way to go!!'''
