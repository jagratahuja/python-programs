# Program ID: G301
# Exercise Type: Explicit Exception Handling
# Tasks Included:
# - Task 1: Review an exception example
# - Task 2: Review how exceptions are handled
# - Task 3: Review when to raise an error
# - Task 4: Apply exception handling to calculator actions

# Original code starts below

# You all would have encountered errors, when running your programs.
# Have you wondered what is an error or bug? Take a look at this video:  https://www.youtube.com/watch?v=auv10y-dN4s
# Can you tell me some of the errors you have faced?
# Let us take a look at the different types of errors and ways to handle them.
''' Task 1:  Exception(al) '''
print("***** Task 1: *****")
print()
# Uncomment each block of code, one at a time, and analyze the output
# Code Block 1
# num=1
# if num == 1
#  print("What is the output?")

# # Code Block 2
# def incrementsal(sal):
#   salary = sal*20/100
#   return salary+sal
# # Call incrementsal() to get the incremented total salary
# print(incrementsal(2000))

# # Code Block 3
# def add(num1,num2):
#   ad=num1+num2
#   return ad
# # Call add() to get the total
# print(add(14,12))

# What do you think happened in each code block?
# Here we are looking at three types of error
# Code Block 1: Compile-Time Error
# - Here the code block has syntactical errors due to which the code fails to compile
# Code Block 2:  Logical Error
# - Here there is an error in the logic of the program. The incremented value should have been added to the existing salary.
# Code Block 3: Runtime Errors
# - Here the error is not detected by the compiler, but only when the program runs the desired output is not seen.

# Can you go ahead and fix the errors?

# An exception is a runtime error which can be handled by the coder.
# There are two ways to handle exceptions:
# - Internal exceptions are raised implicitly (automatically) by the run-time system.
# - Python also provides a mechanism to raise an exception explicitly.
# Let us start with explicit exception handling.
''' Task 2:  Try and Succeed '''
print("***** Task 2: *****")
print()
# An exception is handled using the following blocks:
# - try
# - except
# - else
# - finally

# try block contains the code where there is a possibility of exceptions
# except block allows you to handle the error
# else block is executed if there is no exception
# finally block contains code that is executed, irrespective of the result of the try- and except blocks
# Note: else and finally blocks are not compulsory
# Uncomment the statement below, click Run

# try:
#   print(y)
# except:
#   print("An exception occurred")

# What did you observe?
# The try block will generate an error, because 'y' is not defined
# Uncomment the statement below, click Run

# try:
#  print("Enjoy your coding classes")
# except:
#  print("Something went wrong")
# else:
#  print("All is well")

# What did you observe?
# The try block does not raise any errors, so the else block is executed.
# # Write a program that asks the user to enter two numbers and displays the sum if numbers are entered else displays an error message.
# try:
#   num1=int(input("Enter a number"))
#   num2=int(input("Enter a number"))
# except:
#   print("Be careful!!! There is an error")
# else:
#   print(num1+num2)

# ''' Task 3: Raise the Error '''
# print("***** Task 3: *****")
# print()
# # You can use raise keyword to throw an exception if a condition has to be satisfied. .
# # The error message can be customized.
# # Uncomment the statements and click Run.

# # What did you observe?
# # You will notice that the custom error message is displayed when the error occurs
# # Write a program asking the user to enter a username which is not more than 15 characters in length. An exception should be raised if the length is greater that.
# username=input("Please enter a username not more than 15 charcters")
# if len(username)>15:
#   raise Exception("Username cannot be more than 15 characters")
''' Task 4: Fix the Calculator '''
print("***** Task 4: *****")
print()
# Do you remember you had created the simple Calculator App in Chapter 3?
# Given below is the code for the calculator App.
# Uncomment the code and include the try-except-else block to:
# - Ensure that the user enters valid numbers
# - Display an error message if the user input is missing

from tkinter import *

window = Tk()
window.title("Calculator")

# Label and Entry widget for user input

lbl = Label(text="Enter the first number",
            bg="orange",
            font=("Arial Bold", 15))
lbl.grid(column=0, row=0)
txt = Entry(window, width=35)
txt.grid(column=0, row=1)

lbl2 = Label(text="Enter the second number",
             bg="orange",
             font=("Arial Bold", 15))
lbl2.grid(column=0, row=3)
txt2 = Entry(window, width=35)
txt2.grid(column=0, row=4)

# Functions for +, -, * and /


def add():
    try:
        a = int(txt.get())
        b = int(txt2.get())
    except:
        print('Please do as I say')
    else:
        ans = a + b
        answerlbl.configure(text=ans)


btnAdd = Button(text="+", command=add, width=10)
btnAdd.grid(column=0, row=5)


def multiply():
    try:
        a = int(txt.get())
        b = int(txt2.get())
    except:
        print('Please do as I say')
    else:
        ans = a * b
        answerlbl.configure(text=ans)


btnmultiply = Button(text="X", command=multiply, width=10)
btnmultiply.grid(column=1, row=5)


def minus():
    try:
        a = int(txt.get())
        b = int(txt2.get())
    except:
        print('Please do as I say')
    else:
        ans = a - b
        answerlbl.configure(text=ans)


btnminus = Button(text="-", command=minus, width=10)
btnminus.grid(column=0, row=6)


def divide():
    try:
        a = int(txt.get())
        b = int(txt2.get())
    except:
        print('Please do as I say')
    else:
        ans = a / b
        answerlbl.configure(text=ans)


btndivide = Button(text="/", command=divide, width=10)
btndivide.grid(column=1, row=6)

# Display output

answerlbl = Label(text="Answer appears here", bg="green", fg="black")
answerlbl.grid(column=0, row=7)

window.geometry('600x300')

window.mainloop()
''' Excellent!! You have done a great job improvising your calculator app.'''
