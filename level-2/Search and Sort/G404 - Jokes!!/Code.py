# Program ID: G404
# Exercise Type: Jokes!!
# Tasks Included:
# - Task 1: Import the GUI, jokes and request libraries
# - Task 2: Set up the selection widgets
# - Task 3: Display a generated joke or a fetched number fact

# Original code starts below

# Have you ever participated in a mystery bag activity? 
# In a mystery bag you are not aware of the content. You just randomly pick the content.
# We will now create an application where our mystery bag will be a database containing jokes and facts.
# The user gets to choose what he wants displayed - jokes or facts.
# Depending on the choice, either a joke or a fact is displayed.
# For developing this project, the key task you will include:
# - Task 1: Import packages
# - Task 2: Setup tkinter window
# - Task 3: Displaying either a Fact or a Joke

'''Task 1: Import Packages'''
# To begin you will import the following packages:
# - tkinter
# - requests
# - Json
# - pyjokes
# You are aware of the first three packages.  What do each of these packages do? 
# The new addition is the pyjokes package.
# The pyjokes module uses the get_joke() function to select and drop a random joke into your application
import requests
import json
from tkinter import *
import pyjokes
from tkinter import ttk


''' Task 2:  Setup tkinter window '''
# Create a window frame for placing your widgets.
# Add a welcome label where the 
#  - font is "Helvetica" , 31, "bold"
#  - background is "white"
#  - foreground is "orange"
tk=Tk()


# Create a combo box that provides the following two dropdown options:
#  - Jokes
#  - Facts
#  - Place the combobox in row 2 and column 1

'''Task 3: Displaying Fact or Joke'''
# Create a function which:
#   - Gets the joke from the pyjoke package and stores it in a variable
#   - Store the facts URL in the variable. Note the URL is: http://numbersapi.com/random/math
#   - Use the requests.get() method to send a GET request to the URL
#   - Store response.text into fact Variable
#   - Use the if-else loop to display either the fact or joke, based on the combobox selection made by the user
#   - Create the button widget that calls the "content" function.
#   - Create a Message widget with the text "Magic appears over here". Set the font to Helvetica and size 20.
#   - Set the window height and width to 1000 x800
#   - Call the window.mainloop() function
def jnf():
  jokes=pyjokes.get_joke()
  facts="http://numbersapi.com/random/"
  getsome=requests.get(facts)
  fact=getsome.text
  if D1.get()=="Jokes":
    L2.configure(text=jokes+" 😊")
  else:
    L2.configure(text=fact+" 😊")

L1=Label(text="Welcome to the Jokes and Facts app",font=("Acquire",31)).grid(column=0,row=0)
ITEMS=["Jokes","Facts"]
D1=ttk.Combobox(tk,values=ITEMS)
D1.grid(column=0,row=1)
B1=Button(text="get me one",font=("Calibri",9),command=jnf).grid(column=0,row=2)
L2=Label(text="",font=("Calibri",9))
L2.grid(column=0,row=3)
tk.geometry("1000x800")
tk.mainloop()
''' Awesome!! You have done a great job'''