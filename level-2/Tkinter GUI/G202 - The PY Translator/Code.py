# Program ID: G202
# Exercise Type: The PY Translator
# Tasks Included:
# - Task 1: Review the translation library setup
# - Task 2: Collect text and a destination language
# - Task 3: Submit the translation and display the response

# Original code starts below

# Have you ever gone outside India?
# Did you struggle understanding their language?
# In this lesson we will make our own translator to translate from one language to another.
# To begin with you need to know what is an API
# API’s is the short form for Application Package Interface.
# API’s are used to connect your program to an external source.
# Imagine you are in India, you need to know the weather in London.
# In this case you will write a program that will use an API to connect to London’s program and receive information.


''''''' Task 1- Okay Google'''''''''
# We will be using Google's help to create our own translator.

# Install the googletrans throught the terminal in black window below the output section

# Type "pip install googletrans" and press enter
# See the magic

'''''''Task 2: Getting the basic! '''''''

# Uncomment the 3 import statements and assign window and the translator

from tkinter import *
from tkinter import ttk
from googletrans import Translator, LANGUAGES
 
window=Tk()
trans = Translator()
welcome=Label(window,text="Welcome to the Translator",font=("Times New Roman",30))
welcome.grid(column=0,row=0)
  
# Create a label with text -“ Welcome to the translator”
# Increase the font size to 30.
# Push it across the Grid in the first row.


# Now Create a label that will ask the user to enter a sentence
ques=Label(window,text="Please Enter a Sentence")
ques.grid(column=0,row=1)
# Add an entry label to accept the sentence from the user in English. 
sentence=Entry(window,justify="center",width=30)
# We  will use one more property called ‘Justify’ and set it to center.
def submitter():
  sen=sentence.get()
  language=langu.get()
  main=trans.translate(text=sen,dest=language,src="English")
  ans.configure(text=main.text)
# Increase the font size to 30. Push it to the grid.
sentence.grid(column=0,row=2)
lang=Label(window,text="Choose a Language")
lang.grid(column=0,row=3)
lan=list(LANGUAGES.values())
langu=ttk.Combobox(window,values=lan,justify="center")
langu.grid(column=0,row=4)
but=Button(window,text="Translate",justify="center",command=submitter)
but.grid(column=0,row=5)
ans=Label(window,text="",justify="center")
ans.grid(column=0,row=10)



'''''''''' Task 3- Windowing it '''''''''

# Create a window size of 600x600
#https://replit.com/@LetsStudy/YCPPYL2C3G3Node1#pyproject.toml

# Add the main loop