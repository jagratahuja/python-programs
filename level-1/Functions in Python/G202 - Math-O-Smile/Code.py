# Program ID: G202
# Exercise Type: Math-O-Smile
# Tasks Included:
# - Task 1: Run a menu for the four basic arithmetic operations
# - Task 2: Check whether a word is a palindrome
# - Task 3: Count words in a sentence
# - Task 4: Draw smileys at random positions

# Original code starts below

''' Task 1: '''
print()
print("***** Task 1: *****")
def add(x, y):
 return x + y
def subtract(x, y):
 return x - y
def multiply(x, y):
 return x * y
def divide(x, y):
 return x / y
z="Y"
while z!="N":
  print("ARITHMETIC CALCULATOR")
  print("")
  num1 = float(input("Enter first number: "))
  num2 = float(input("Enter second number: "))
  print("Select the Operation")
  print("")
  print("1. Add")
  print("2. Subtract")
  print("3. Multiply")
  print("4. Divide")
  print("")
  choice = input("Enter choice(1,2,3 or 4):")
  result = 0
  if choice == '1':
      result = add(num1, num2)
  elif choice == '2':
      result = subtract(num1, num2)
  elif choice == '3':
      result = multiply(num1, num2)
  elif choice == '4':
      result = divide(num1, num2)
  else:
      print("Invalid Input")
  print("Result = ", result)
  z = input("Do you want to continue (y/n) ?")
  if z.upper() == 'N':
    print("Bye!!")
    break

''' Task 2: '''
print()
print("***** Task 2: *****")
def reversing(inputs):
  rev=""
  for i in inputs:
    rev=i+rev
  if inputs==rev:
    print("It is a Palindrome")
  else:
    print("It is not a palindrome")
word=input("Enter the word you need to check for its palindrome")
reversing(word)

''' Task 3: '''
print()
print("***** Task 3: *****")
def wordcount(text):
 upper=0
 lower=0
 digit=0
 for k in text:
   if k.isdigit():
     digit=digit+1
   elif k.isupper():
     upper=upper+1
   elif k.islower():
     lower=lower+1 
   else:
     pass 
 print("Upper Case: ",upper,"\nLower Case: ",lower,"\nDigits: ",digit)   
 
text=input("Enter a sentence: ")
wordcount(text)


''' Task 4:  Random Smileys '''
print("***** Task 4: ******")
print()
# Using Turtle Graphics and the random package, create smiley faces that fill up the turtle screen.
# Your smiley face needs to be a yellow circle, with blue eyes and black smile. 
# A part of the program has been created for you.
# Uncomment the statements below and complete the code for the head and eyes by specifying the:
# - PenColor
# - Radius of the circle
# - Fill color
# Note: The coordinates for the smiley is already been coded.

import random
import turtle
t = turtle.Pen()
t.hideturtle()
turtle.bgcolor("black")
def draw_smiley(x,y):     
    t.penup()
    t.goto(x,y)
    t.pendown()
# Head
    t.pencolor("yellow")
    t.fillcolor("yellow")
    t.begin_fill()
    t.circle(50)
    t.end_fill()
# Left eye
    t.penup()
    t.goto(x-15, y+60)
    t.pendown()
    t.fillcolor("blue")
    t.begin_fill()
    t.circle(10)
    t.end_fill()
# Right eye
    t.penup()
    t.goto(x+15, y+60)
    t.pendown()
    t.begin_fill()
    t.circle(10)
    t.end_fill()
# Mouth
    t.penup()
    t.goto(x-25, y+40)
    t.pendown()
    t.pencolor("black")
    t.pensize(5)
    t.goto(x-10, y+20)
    t.goto(x+10, y+20)
    t.goto(x+25, y+40)
for i in range(50):
    x = random.randrange(-200,200)
    y = random.randrange(-200,200)
    draw_smiley(x,y)