# Program ID: G302
# Exercise Type: Implicit Exception Handling
# Tasks Included:
# - Task 1: Build a weather lookup, convert its temperature and display a warm or cold message

# Original code starts below

from tkinter import *
import requests
import os
import json

window=Tk()

welcome=Label(text="Welcome to the Weather App!", font=("Arial",20))
welcome.grid(column=0,row=1)


place_lbl=Label(text="Please enter the name of the place", font=("Arial",15))
place_lbl.grid(column=0,row=2)



place=Entry(width="30",font=("Arial",20),justify="center")
place.grid(column=0,row=3)


def weather():
  location=place.get()
  key=os.environ.get("OPENWEATHER_API_KEY")
  if not key:
    temperature.configure(text="Set OPENWEATHER_API_KEY to look up the weather.", bg="red")
    return
  api="https://api.openweathermap.org/data/2.5/weather"
  response=requests.get(api, params={"q":location,"appid":key})
  x = response.json() 
  if(KeyError):
    temperature.configure(text="Invalid country/place name", bg="red")
  if(ValueError):
    temperature.configure(text="Please do not irritate me.",bg="gray")
  y=x["main"]
  current_temperature = round(y["temp"]-273.15)
  
  if(current_temperature>25):
   temperature.configure(text=current_temperature, bg="yellow")
   description.configure(text="It appears to be hot")
  else:
    temperature.configure(text=current_temperature, bg="light blue")
    description.configure(text="It appears to be cold")




find=Button(text="Find it!", command=weather)
find.grid(column=0,row=4)


temperature=Label(text=" ",font=("Arial",20))
temperature.grid(column=0, row=5)

description=Label(text="Something about the place!",font=("Arial",20), bg="black", fg="white")
description.grid(column=0, row=6)


window.geometry('600x400')
window.mainloop()