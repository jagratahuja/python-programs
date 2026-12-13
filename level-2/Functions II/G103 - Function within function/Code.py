# Program ID: G103
# Exercise Type: Function within function
# Tasks Included:
# - Task 1: Attempt a numeric transform using nested conditions
# - Task 2: Assign remarks to marks stored in nested dictionaries
# - Task 3: Choose a perimeter calculation from a menu
# - Task 4: Use a second menu to draw a shape

# Original code starts below

# You have seen how if-else can be used in lambda functions.
# Can a nested if-else be used in lambda functions?
# Lets try it out.


print("***** Task 1: *****")
print()
# Uncomment the statement below and click Run
# x = lambda n: n if n%5 == 0 else ( n**2 if n%2 == 0 else n**3 )
# print(x(6))
# print(x(3))
# print(x(15))
# What did you observe?
# The lambda function returns the: 
# - number as is if divisible by 5 
# - square of number if number is even 
# - cube of the number if the number is not even or not divisible by 5
# Here a nested if else is used inside the lambda function.
# Write a program using a lambda function that: 
# - Accepts a number 
# - If the number is less than 15 then return the number multiplying it by 3
# - If the number is between 15 to 25 then return the number multiplying it by 2
# - Else returns the number as is
func=lambda num: num*3 if num<15 else (num*2 if num>15 and num<25 else num)
number=int(input("Please enter a number"))
print(func(number))

print("***** Task 2: *****")
print()
# Uncomment the statements below and click Run.
subj = {1: {'name': 'John', 'math': 95, 'science': 90},
      2: {'name': 'Martha','math': 65, 'science': 80},
      3: {'name': 'Josh','math': 72, 'science': 90}}
for i in range(1,4):
 print("Name: ",subj[i]['name'])
 if subj[i]['math']>=85:
   print("Math: ",subj[i]['math'])
   print("Outstanding")
 elif subj[i]['math']>65 and subj[i]['math']<=84:
   print("Math: ",subj[i]['math'])
   print("Excellent")
 else:
   print("Math: ",subj[i]['math'])
   print("Join the refresher course")
 if subj[i]['science']>=85:
   print("Science: ",subj[i]['science'])
   print("Outstanding")
 elif subj[i]['science']>65 and subj[i]['science']<=84:
   print("Science: ",subj[i]['science'])
   print("Excellent")
 else:
   print("Science: ",subj[i]['science'])
   print("Join the refresher course")
# What did you observe?
# The statement above displays the values of the  nested dictionary subject.
# Modify the program to return the following remarks if the score in the subject is:
# - 85 or higher gets "Outstanding"
# - Between 65 and 84 gets "Excellent"
# - Be user-defined and lambda functions to find the perimeter of :
# - rectangle [Formula: 2*(length+width)]
# - square [Formula: 4*length of side]
# - circe[Formula: 2*(3.14*radius)]
def choice():
  choic=int(input("Press 1 for Rectangle\nPress 2 for square\nPress any key for circle"))
  if choic==1:
    rec_choicel=int(input("Please enter the length of the rectangle"))
    rec_choiceb=int(input("Please enter the breadth of the rectangle"))
    rec=lambda l,b: 2*l+2*b
    print(rec(rec_choicel,rec_choiceb))
  elif choic==2:
    side=int(input("Please enter the side of the square"))
    square=lambda s: 4*s
    print(square(side))
  else:
    radius=float(input("Please enter the radius"))
    circle=lambda r:2*(3.14*r)
    print(circle(radius))
choice()

print("***** Task 4: *****")
print()

# Write  a menu based  program using user-defined, lambda functions and turtle to draw :
# - Circle
# - Rectangle
# - Square
import turtle
input_1=int(input("Plaese press 1 for circle\nPress 2 for rectangle\nPress any key for square"))
def square():
  for i in range(4):
    turtle.forward(100)
    turtle.left(90)
def rectangle():
  for i in range(2):
    turtle.forward(100)
    turtle.left(90)
    turtle.forward(50)
    turtle.left(90)
def circle():
  turtle.circle(50)
ques= lambda x: circle() if x==1 else (rectangle() if x==2 else square())
u=ques(input_1)






'''Awesome!! You have created fantastic menu-based programs.'''













