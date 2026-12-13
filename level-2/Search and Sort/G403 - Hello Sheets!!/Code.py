# Program ID: G403
# Exercise Type: Hello Sheets!!
# Tasks Included:
# - Task 1: Review the spreadsheet and form setup
# - Task 2: Collect a name and favourite place
# - Task 3: Send the two fields to a configured form from a callback

# Original code starts below

# In this node we will be integrating Google Sheets with Python
''' Task 1:Google sheets setup and Importing '''

# Can you import Requests and Tkinter?
from tkinter import *
import requests
import os
# Can you import all(*) from tkinter?
'''''' 'Task 2:  Get the user information' ''''''

# Create the tkinter window
main = Tk()

# For the name label widget set the
# label text to get the appropriate information
# font as Arial Bold,20
# background as black
# foreground as white
# grid location column 1 and row 1
l1 = Label(main, text="Enter ur name", justify="center").grid(column=1, row=1)

# For the name entry widget set the
# widget name as ent_name
# font as Arial, 20 and center justified
# grid location in column 1 and row 2
e1=Entry(main,justify="center")
e1.grid(column=1,row=2)

l2 = Label(main, text="Enter ur fav place", justify="center").grid(column=1, row=3)
e2=Entry(main,justify="center")
e2.grid(column=1,row=4)
'''''Task 3: Lets push the function''' ''

def push():
  name=e1.get()
  place=e2.get()
  url=os.environ.get("FORM_RESPONSE_URL")
  name_field=os.environ.get("FORM_NAME_FIELD")
  place_field=os.environ.get("FORM_PLACE_FIELD")
  if not url or not name_field or not place_field:
    print("Set FORM_RESPONSE_URL, FORM_NAME_FIELD and FORM_PLACE_FIELD before submitting.")
    return

# Add your URL with entry ids added to it.
# Make sure you use the variable URL for it.
# Concat the variables 'name' and 'place' to the the google sheet link

  if not url.startswith("https://"):
    print("Use an HTTPS form URL.")
    return
  try:
    response = requests.post(url, data={name_field: name, place_field: place}, timeout=10, allow_redirects=False)
    response.raise_for_status()
  except requests.RequestException:
    print("Form request failed.")
    return
  print("Form response status:", response.status_code)
# Create a button widget where the:
# Text is “Save it”, width = 20 , command=push
# Grid location column = 1 and row=5
b1=Button(main,text="Save it!!!!!",command=push).grid(column=1,row=5)
'''''' '''''' '''''' '''''' '''''' '''''' '''''' ''

# Set the window size using Geometry to 900x600
# Add the mainloop to the window
