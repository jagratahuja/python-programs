# Program ID: G301
# Exercise Type: Covid Tracker - India
# Tasks Included:
# - Task 1: Import the display and data packages
# - Task 2: Build a state selector
# - Task 3: Fetch and display figures for the selected state

# Original code starts below

# The Covid pandemic has created a lot of anxiety in everyone.
# Do you check the number of Covid cases everyday? 
# How do you go about it?  
# Let's build a Covid tracker, that gives you the latest statistics.

''' Task 1: Import Packages '''
# To begin with you need to import
# - tkinter
# - states from the covid_india package
# - ttk from tkinter
#   * from tkinter
#  Why do we need the covid_india package?
# It is a python package that records and provides data for the COVID-19 cases in India.  
from tkinter import *
from tkinter import ttk
from covid_india import states
'''Task 2: Setup the tkinter window '''
# Create a window frame for placing your widgets
window=Tk()

# Create a welcome label where the:
# - text says "Welcome to the Covid 19 India tracker app"
# - Set font as Arial, bold and at size 20
#- Set the bg="brown",fg="white",width="47"
# Place the label widget in row 1, column 2
welcome=Label(window,text="Welcome to the Covid 19 India tracker app\nSelect the state you live in to see the statistics")
welcome.grid(column=0,row=0)

# Create a state entry label where the:
# -text says "Select the state you live in to see the statistics"
# - Set font as Arial and size 25
# Place the label widget in row 2, column 2
st=["Andhra Pradesh","Arunachal Pradesh ","Assam","Bihar","Chhattisgarh","Goa","Gujarat","Haryana","Himachal Pradesh","Jammu and Kashmir","Jharkhand","Karnataka","Kerala","Madhya Pradesh","Maharashtra","Manipur","Meghalaya","Mizoram","Nagaland","Odisha","Punjab","Rajasthan","Sikkim","Tamil Nadu","Telangana","Tripura","Uttar Pradesh","Uttarakhand","West Bengal","Andaman and Nicobar Islands","Chandigarh","Dadra and Nagar Haveli","Daman and Diu","Lakshadweep","Delhi","Puducherry"]
sta=ttk.Combobox(window,values=st)
sta.grid(column=0,row=1)
def search():
  state=sta.get()
  final=states.getdata(state)
  lbl.configure(text="Active Cases:"+str(final['Active'])+"\nDeath:"+str(final['Death']))
# Create a list with names of states. You can start with:
# -Maharashtra
# -Delhi
# -Karnataka
btn=Button(window,text="Get Statistics",command=search)
btn.grid(column=0,row=2)

# Create a combo box to display the state options.
# Place this combo box in row 3, column 2
lbl=Label(window,text="")
lbl.grid(column=0,row=3)
'''Task 3: Search Function '''

# Create a function called search:

# - Based on the state selected, get the data from the states sub module (that you have imported). [Hint: Use the getdata() function]
# - Store the data in a dictionary called "find"
# Store the value for each of the following keys in an appropriate variable:
# - Total
# - Active
# - Cured
# - Death
# Create labels to display the above data.
# Create a button which invokes the search button when clicked
# Set the window size to 900 x 600
# Invoke the mainloop() function


'''Awesome. You have bulit a very useful app.'''
