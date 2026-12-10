# Program ID: G101
# Exercise Type: Fun(c)y Functions
# Tasks Included:
# - Task 1: Define and call greeting and introduction functions
# - Task 2: Review a commented function that displays a student name
# - Task 3: Review commented addition and multiplication functions
# - Task 4: Calculate circle measurements with a function
# - Task 5: Convert a number of weeks to seconds

# Original code starts below

''' Task 1: '''
print()
print("***** Task 1: *****")

#Define a user-defined function
def welcome(greeting):
  print("Welcome to Cuemath Python class!!",greeting)
  return "gift"

#Call the function
r=welcome("Salut, Hi, Namaste")
print(r)
 
def jagrat(name,grade):
  print("Hi, I am",name,"studying in grade",grade)
name=input("Enter your name fast")
grade=input("Enter your grade fast")
jagrat(name,grade)
''' Task 2: '''
print()
print("***** Task 2: *****")
"""
def studentdetails(name):
  print("Name is:", name)
studname=input("Enter your name: ")
studentdetails(studname)
"""

''' Task 3: '''
print()
print("***** Task 3: *****")
"""
#Define the function
def addition(x,y):
  z=x+y
  return z
#Call the function
num1=int(input("Enter the first number: "))
num2=int(input("Enter the second number: "))
print("The sum is: ",addition(num1,num2))

def multiply(x,y,z):
  a=x*y*z
  return a
num=int(input("Enter the first number:"))
num1=int(input("Enter the second number:"))
num2=int(input("Enter the third number:"))
print("The multiply is ",multiply(num,num1,num2))
"""
''' Task 4: '''
print()
print("***** Task 4: *****")
radius=float(input("Enter the radius!!!"))
def a_c(radius):
  print(2*3.14*radius,"is the perimeter")
  area=(str(3.14*radius*radius)+" is the area")
  return area
print(a_c(radius))


''' Task 5: '''
print()
print("***** Task 5: *****")
weeks=int(input("Enter the number of week to convert to seconds"))
def week(number):
  seconds=number*24*3600*7
  return seconds
print(week(weeks))
        