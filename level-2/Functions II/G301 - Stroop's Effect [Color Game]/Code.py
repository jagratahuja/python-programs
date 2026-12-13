# Program ID: G301
# Exercise Type: Stroop's Effect [Color Game]
# Tasks Included:
# - Task 1: Display a word in a colour and score the player's colour-name response

# Original code starts below

# Do you like brain teasers? 
# Can you share one? 
# Ready to create one.

''' Task 1:  Stroops Effect  '''
print("***** Task 1: *****")
print()
# Watch this video:  https://www.youtube.com/watch?v=O2rRZmeFi_M
# What was the video all about? 
# What you just watched is called Stroop's Effect.
# It occurs when you must say the color of a word but not the name of the word. 
# Let's create this game using  Tkinter and Math Module functions
# The rules of the game are :
# - Guess the colour displayed
# - If the guess is right the score will increase by the power of 2
# - If the guess is wrong the score will decrease by the power of 2 
# Write the algorithm (as comments) for the game. 
# Remember the game needs to be created using Tkinter and Math module functions
#Import tkinter math and random
from tkinter import *
import random
import math
#do the basics of tkinter
main=Tk()
main.title("The Stroop Test")
main.geometry("600x400")
#2 label
colors=["green","yellow","red","blue","black","orange","purple","brown"]

def func():
 global score
 global color
 global names
 #score=2
 color=random.choice(colors)
 names=random.choice(colors)
 Label4.config(fg=color,text=names)
 name.focus_set()
  
def ch_score(event):
 global score
 if name.get() == color:
   score= math.ceil(math.pow(score,2))
   Label3.config(text = "Score: " + str(score))
   name.delete(0, END)
 else:
   score= math.ceil(math.pow(score,1/2))
   Label3.config(text = "Score: " + str(score))
   name.delete(0, END)
   name.focus_set()
score=2
Label1=Label(main,text="The Stroop Test",justify="center")
Label1.grid(column=0,row=0)
Label2=Label(main,text="Type in the colour of the words, and not the word text!\nClick the button to get the color",justify="center")
Label2.grid(column=0,row=1)
#1 entry
name=Entry(main,justify="center")
name.bind("<Return>",ch_score)
name.grid(column=0,row=2)
#1 button
button1=Button(main,text="Get the color",justify="center",command=func)
button1.grid(column=0,row=3)
#2 labels
Label3=Label(main,text="Score: "+str(score),justify="center")
Label3.grid(column=0,row=4)
Label4=Label(main,font=("calibri",60))
Label4.grid(column=0,row=5)
main.mainloop()
''' Great!! You aced the game. Kudos. '''