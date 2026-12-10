# Program ID: G101
# Exercise Type: Starting out with Tkinter
# Tasks Included:
# - Task 1: Create and configure a window
# - Task 2: Add buttons and a click action
# - Task 3: Add text using labels
# - Task 4: Run the window's event loop

# Original code starts below

#Tkinter is a library in Python that allows us to build Python based Apps.
#It adds a Graphical User Interface to it. 
#This Interface will allow us to add Buttons, texts and other elements to our program
#Uncomment tasks one by one.
#Task 1- Importing it right!
from tkinter import *
window = Tk()
window.title("Hello world")
window.configure(bg="red")
#Task 2-Buttoning it!
  #Let's add a button to our app using the button widget
  #Uncomment the lines
def click():
  l.configure(text="ok")
btn=Button(window,text="Click me!",bg="yellow",fg="blue",activebackground="cyan",activeforeground="white",command=click)
  
  #Pushing the button to the grid. Uncomment the line and click on run
  
btn.grid(column=0, row=0)
# btn.place(x=200,y=200)
b=Button(window,text="hello",bg="blue",fg="yellow")
b.grid(column=1, row=1)
l=Label(window,text="gdjfhjd")
l.grid(column=1,row=0)
lab=Label(window,text="hi",bg="green",fg="blue")
lab.grid(column=0,row=1)
#********Task 2 end***********


  #Task 3- Texting it!
  #Now let's add a label of text beside the button
  #Label widget is used to add text to our window

  #lbl = Label(window, text="Hello,Let's Code")

  #pushing the label to the grid.Uncomment the lines and run

  #lbl.grid(column=2, row=0)
#********** Task 3 end *********
  
#Task 4-Doing it on your own

  #Now let's add one label and button on our own
  #Hint: You need to make 1 new variable for label and 1 new variable for button

  #Hint 2: You need to increase the value of row by 1. So that they are shown in a new line
  
   #lbl2=Label(window, text="Learning with Tkinter")
   #lbl2.grid(column=1, row=1)

   #btn2=Button(window, text="Click me again")
   #btn2.grid(column=2, row=1)
   
#*********** Task 4 end **************
window.geometry('400x400')
window.mainloop()