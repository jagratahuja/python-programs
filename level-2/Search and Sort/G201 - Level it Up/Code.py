# Program ID: G201
# Exercise Type: Level it Up
# Tasks Included:
# - Task 1: Group courses into three levels
# - Task 2: Search a list for the subject
# - Task 3: Connect the search to a Tkinter entry

# Original code starts below

# Imagine you were given a choice to select a course based on your subject preference.
# It would give you a wide variety of choices.
# Ready to create a course selection  program in Python.
# The key tasks you will need to perform are:
#  - Task 1: Creates three levels of courses with different subjects. For example:
#     - level1= Logo, QBasic, C++
#     - level2= Javascript, HTML, CSS
#     - level3= Python, Javascript
# Task 2:  Use the Linear  search algorithm to check if  the subject is available.
# Task 3: Provide a GUI interface with  Interactivity [Use Tkinter]
# Gets the user to input the subject of interest
# Display the Level details that matches the subject requirement
# Note: If the subject is unavailable, request the user to visit the nearest training centre.
from tkinter import *
window=Tk()
window.title("Course Selection")
''' Task 1:  Course Levels '''
print("***** Task 1: *****")
print()
# Creates three levels of courses with different subjects.

L1=["Logo","QBasic","C++"]
L2=["HTML","CSS","PHP"]
L3=["Python","Javascript"]

''' Task 2:  Search Algorithm '''
print("***** Task 2: *****")
print()
# Create the Linear search algorithm to check availability of the subject in course levels


def linear(list,lang):
  for i in range(len(list)):
    if list[i]==lang:
      return True
def check(event):
  getting=Entry1.get()
  l1test=linear(L1,getting)
  l2test=linear(L2,getting)
  l3test=linear(L3,getting)
  if l1test==True:
    Label4=Label(window,text="Level 1\n"+str(L1)).grid(column=0,row=4)
  if l2test==True:
    Label4=Label(window,text="Level 2\n"+str(L2)).grid(column=0,row=4)
  if l3test==True:  
    Label4=Label(window,text="Level 3\n"+str(L3)).grid(column=0,row=4)
''' Task 3: User Interactivity '''
print("***** Task 3: *****")
print()
# Use Tkinter to
#  - Get the user to input their subject of interest
#  - Display the Level details that match to the subject requirement
# Note: If the subject is unavailable, request the user to visit the nearest training centre.
Label1=Label(window,text="COURSE SELECTION").grid(column=0,row=0)
Label2=Label(window,text="Enter the Language you are searching for").grid(column=0,row=1)
Label3=Label(window,text="Press Enter key when you are done").grid(column=0,row=2)
Entry1=Entry(window,width=20)
Entry1.grid(column=0,row=3)
Entry1.bind("<Return>",check)





window.geometry("600x600")
''' Excellent!! Nice start with a great application. '''