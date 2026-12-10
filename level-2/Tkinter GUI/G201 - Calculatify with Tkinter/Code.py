# Program ID: G201
# Exercise Type: Calculatify with Tkinter
# Tasks Included:
# - Task 1: Set up the calculator window
# - Task 2: Read two numbers and connect buttons to arithmetic functions
# - Task 3: Set the window size and launch its event loop

# Original code starts below

# Have you ever used a calculator app?
# How does it look?
# What is the purpose of using a calculator?
# We will learn how to make our very own calculator
# Our calculator will be based on tkinter
# Let's start developing it.

''''TASK 1: Importing it right'''''

# Import and initialize the Tkinter window
# Uncomment the lines below

from tkinter import *
window=Tk()
window.title("Calculatify")

''''TASK 2: Creating lines'''''

# Now let's create the labels and entry widgets
# Uncomment the lines

lbl=Label(text="Enter the first number", bg="orange", font=("Arial Bold", 15))
lbl.grid(column=0, row=0)
txt = Entry(window,width=35)
txt.grid(column=0, row=1)

# Create another label and entry widget for getting another number
label=Label(text="Enter the second number", bg="orange", font=("Arial Bold", 15))
label.grid(column=0, row=3)
text = Entry(window,width=35)
text.grid(column=0, row=4)

def addition():
  num1=int(txt.get())
  num2=int(text.get())
  add=num1+num2
  ans.configure(text=add)
def subtraction():
  num1=int(txt.get())
  num2=int(text.get())
  subtract=num1-num2
  ans.configure(text=subtract)
def multiplication():
  num1=int(txt.get())
  num2=int(text.get())
  mul=num1*num2
  ans.configure(text=mul)
def division():
  num1=int(txt.get())
  num2=int(text.get())
  div=num1/num2
  ans.configure(text=div)
ans=Label(window)
ans.grid(column=0,row=6)
btn1=Button(window,text="Addition",bg="black",fg="green",command=addition)
btn1.grid(column=1,row=0)
btn2=Button(window,text="Subtraction",bg="black",fg="green",command=subtraction)
btn2.grid(column=1,row=1)
btn3=Button(window,text="Multiplication",bg="black",fg="green",command=multiplication)
btn3.grid(column=1,row=2)
btn4=Button(window,text="Division",bg="black",fg="green",command=division)
btn4.grid(column=1,row=3)
ans=Label(window)
ans.grid(column=0,row=6)
window.geometry('600x300')
window.mainloop()






''''TASK 3: Windowing it!'''

# Now that we have all the widgets set up.
# Can you give the window a size (600x300) and add the mainloop() function to the window
# This will help us run the code and check the output

''' Awesome! You have successfully completed the first part of your calculator app '''
