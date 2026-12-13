# Program ID: G303
# Exercise Type: Fractal Trees
# Tasks Included:
# - Task 1: Draw a tree by recursively shortening and branching its limbs

# Original code starts below

# Have you seen the structure of a tree?
# A tree is called a fractal.
# What is a fractal tree?
# Let's find out.
''' Task 1:  Recursive Fractal Trees '''
print("***** Task 1: *****")
print()
# A fractal tree is a tree created by recursive branching.
# Each branch of the tree is itself a smaller tree shape.
# Let's take an example of how the tree gets created.
# The tree trunk of say length 100 splits into two branches of
# - Length 75 and
# - Each making an angle of 20 in the direction of the trunk
# Both of these branches divide into two branches each of length = length-15.
# This continues till the branch length reaches 5.
# Write a program using turtle graphics to create a fractal tree.
# Hint: Use recursive function to create the tree
import turtle

turtle.goto(0, -100)
turtle.pensize(5)
turtle.color("brown")
turtle.left(90)
turtle.forward(100)
length = 75


def branch(length):
    if length > 5:
        #turtle.right(10)
        turtle.forward(length)
        turtle.right(20)
        branch(length - 15)
        turtle.left(40)
        branch(length - 15)
        turtle.right(20)
        turtle.back(length)


branch(length)

# Note: Once you have created the program, try running this program with different tree lengths - for example: 100, 80
''' Awesome!! That is a real beautiful fractal tree you have there! '''
