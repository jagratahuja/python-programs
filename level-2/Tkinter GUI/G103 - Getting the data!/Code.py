# Program ID: G103
# Exercise Type: Getting the data!
# Tasks Included:
# - Task 1: Add an entry field
# - Task 2: Add a prompt label
# - Task 3: Handle a button click using the entered value

# Original code starts below

# We will make our own app with Entry widget
# This widget will get the user input and store input


from tkinter import *
window = Tk()
window.title("Hello world")
 


''''Task 1'''

# create an entry widget and pust it to the grid
# store it to the txt variable
# use window and width as parameters

# uncomment the code below and run the program

txt=Entry(window, width=10)
txt.grid(column=0, row=2) 
# what do you observe?
 

'''' Task 2 '''

# Let's add a label widget
# adding a text of "Enter your name"
# Pushing it to row=1
# This will appear above the entry widget


lbl=Label(text="Enter your name")
lbl.grid(column=0,row=1)


''''Task 3'''
# Defining a function to print an message after getting a name

# Printing a message with the name from the user
# Clicked function will get the text from the entry widget
# configure function will change the Label
# Uncomment the lines below

def clicked():
 lbl.configure(text="Happy coding, "+txt.get())


# The button will have the command of the clicked function
# This will run the clicked function everytime the button is clicked.

#uncomment the code and click on run

btn=Button(text="Click me", command=clicked)
btn.grid(column=0, row=3)





window.geometry('400x400')
window.mainloop()
