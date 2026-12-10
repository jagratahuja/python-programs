# Program ID: G102
# Exercise Type: Deep dive into Widgets
# Tasks Included:
# - Task 1: Configure the window and button colours
# - Task 2: Define functions for button clicks
# - Task 3: Connect two buttons to the callbacks

# Original code starts below

#Great let's deep dive into Widgets in Tkinter
#Let's learn about how to use functions with Tkinter and customising the buttons and labels


from tkinter import *

window = Tk()

window.title("Hello world")
#TASK 2 Adding functions
  #We need to define functions to use them with the buttons
    #Here the clicked function will change the text in label widget and change the background colour as well.
   
   #uncomment and try clicking on the button


 #def clicked():
 #lbl.configure(text="Button was clicked !!", bg="white")


#TASK 1 Changing colours
 #Inorder to change the colour of the button, we add bg and fg to it
  #BG stands for the background color and FG stands for the foreground color.
   #Try changing the bg and adding a fb

   #After modifying it, uncomment and run


#btn = Button(window, text="Click me!", bg="orange", command=clicked)

#What do you observe? Can you see the changed colours?

# btn.grid(column=1, row=0)


#Uncomment this and run it.
#lbl = Label(window, text="Hello,Let's Code", bg="orange", fg="red")
# lbl.grid(column=2, row=0)


#Task 3: Quick Challenge
#Now for your challenge, you need to add a button that should bring the bg of the button back to orange
#Hint: Add one more button to the window. Define it using btn2 and create a function called Declick.
#Hint 2: Use the same configure to change the bg as text. Separated by ,
#Hint 3: Click should change the bg to white
#Hint 4: Declick should change it back to orange
def click():
  window.configure(bg="blue")
def declick():
  window.configure(bg="yellow")
  
btn=Button(window,text="Button 1",bg="orange",fg="green",command=click)
btn.grid(column=0,row=0)
btn2=Button(window,text="Button 2",bg="red",fg="green",command=declick)
btn2.grid(column=1,row=0)


window.geometry('400x400')
window.mainloop()
