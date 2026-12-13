# Program ID: G102
# Exercise Type: Linear All Through
# Tasks Included:
# - Task 1: Search a list containing strings and numbers
# - Task 2: Search sample phonebook records by name
# - Task 3: Review the colour-list drawing example
# - Task 4: Compare timed random and sequential colour checks in a Turtle drawing

# Original code starts below

# Take a look at this video: https://www.youtube.com/watch?v=XuiJ8sLBBTA
# How did the girl search for the treasure? [Wait for the student to answer]
# She looked at each treasure chest one after the other in a sequence..
# That is how a linear search works.
# Let's take a look at how it is implemented in Python.



''' Task 1:  Linear Search '''
print("***** Task 1: *****")
print()
# Assume you have a list of numbers.
# You need to search for the number x. 
# Uncomment the statements below and analyze the code.
list=[12,"e",17,35,79,"fh","qwerty",567,"ads"]
def search(inputlist,x):   
 for i in range(len(inputlist)): 
   if str(inputlist[i]) == str(x): 
     return True
user=input("Enter the item you want to search in the list??")
var=search(list,user)
if var == True:
  print("Item Present")
else:
  print("Item Not Present")
# What is the logic applied in the program? 
# The program does a linear search for the item x, by
#  - Starting from the leftmost element of the list,
#  - Comparing the item x with each element of the list (inputlist).
# Modify the program to:
#  - Create a list consisting of numbers and strings 
#  - Take the search item input from the user
#  - Call the search function to find out the availability item in the list.
#  - Hint: Modify the search function to work with integers and strings


''' Task 2: Phonebook  '''
print("***** Task 2: *****")
print()
# Write a program to create a:
# - phonebook consisting of the Cuemath teacher name and phone number
# - search function that takes the name as the argument and returns the number
details={"Alex":1001,"Casey":1002,"Morgan":1001}
def searchname(dic,name):
  for i in dic.keys():
    if i.lower()==name.lower():
      return dic[i]
name=input("Whose phone number you want to search??")
search=searchname(details,name)
if search==None:
  print("The phone number is not present.")
else:
  print(name,search)
''' Task 3:  Color balls '''
print("***** Task 3: *****")
print()
# Write a program that searches for a color in a color list.
# If the color is available, use the color in the list to draw circles 
# If not it appends it to the color list, and then draws circles using colors in the list.
# Hint: Use turtle for drawing the circles
#       Use random module to generate the x and y position
import turtle
import random
import timeit
# list=["Black","Yellow","Green","Blue","Red","Pink","Purple","Orange","Violet","Gold","Cyan"]
# user=input("Enter the color you want the circle of?")
# def color_search(list,color):
#   for i in range(len(list)):
#     if str(list[i])==str(color):
#       return i
# def draw(list):
#   for i in list:
#     x=random.randint(-100,100)
#     y=random.randint(-150,150)
#     turtle.penup()
#     turtle.goto(x,y)
#     turtle.pendown()
#     turtle.fillcolor(i)
#     turtle.begin_fill()
#     turtle.circle(25,360)
#     turtle.end_fill()
# variable=color_search(list,user)
# if variable==None:
#   list.append(user)
#   draw(list)
# else:
#   draw(list)
''' Task 4: Get the color moving '''
print("***** Task 4: *****")
print()
# Modify the program in Task 3 to search for the color using:
# - Random Search
# - Linear Search
# [Hint: Use timeit.default_timer() function]
# What is your observation? What do you think is the reason? 
def random_search(list1,color1):
  while True:
    i=random.choice(list1)
    if i==color1:
      return i
    else:
      return 0
def color_search(list,color):
  for i in range(len(list)):
    if str(list[i])==str(color):
      return i
def draw(list):
  turtle.clearscreen()
  for i in list:
    x=random.randint(-100,100)
    y=random.randint(-100,100)
    turtle.penup()
    turtle.goto(x,y)
    turtle.pendown()
    turtle.fillcolor(i)
    turtle.begin_fill()
    turtle.circle(25,360)
    turtle.end_fill()
    
list=["black","yellow","green","blue","red","pink","purple","orange","violet","gold","cyan"]
print("Random Search....")
user=input("Enter the color you want the circle of?")
start=timeit.default_timer()
variable_1=random_search(list,user)
if variable_1==0:
  list.append(user)
  draw(list)
else:
   draw(list)
end=timeit.default_timer()
tot=end-start
print(tot)
list=["black","yellow","green","blue","red","pink","purple","orange","violet","gold","cyan"]
print("Linear Search.....")
user=input("Enter the color you want the circle of?")
start1=timeit.default_timer()
variable=color_search(list,user)
if variable==None:
  list.append(user)
  draw(list)
else:
  draw(list)
end1=timeit.default_timer()
tot1=end1-start1
print(tot1)
