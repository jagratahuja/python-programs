# Program ID: G302
# Exercise Type: Covid Tracker - International
# Tasks Included:
# - Task 1: Set up the tracker and display global figures
# - Task 2: Add a country lookup
# - Task 3: Configure and run the window

# Original code starts below


'''''''''''Task 1: Running the start!'''''
# We will learn how to make a Covid19 International Tracker
# Click on run see the output

from covid import Covid
import tkinter 
from tkinter import *
from tkinter import ttk


covid=Covid()


main=Tk()

main.title('Covid19 Tracker')
Label(main,text='Corona Virus(COVID-19) Global Tracker',font=('Helvetica 12 bold',30)).grid(row=1,column=1,pady=10)


Label(main,text='Total confirmed cases: '+str(covid.get_total_confirmed_cases()),font=('Helvetica 12 bold',20),bg="light blue").grid(row=2,column=1)

Label(main,text='Total deaths: '+str(covid.get_total_deaths()),font=('Helvetica 12 bold',20),bg="red").grid(row=4,column=1)

#Label(main,text='Total recoveries: '+str(covid.get_total_recovered()),font=('Helvetica 12 bold',20),bg="white").grid(row=5,column=1)
def place():
  country=box.get()
  case=covid.get_status_by_country_name(country)
  lAbEl.configure(text="Confirmed Cases: "+str(case['confirmed'])+"\nDeaths: "+str(case['deaths']))
'''''''''''Task 2: Creating things.'''''
# Create a label with the text "Select a country for individual statistics". 
# Push it to row 6 and column 1
lbl=Label(main,text="Select a country for individual statistics")
box=Entry(main,width=40)
but=Button(main,text="find it!",command=place)
lbl.grid(column=1,row=5)
box.grid(column=1,row=6)
but.grid(column=1,row=7)
lAbEl=Label(main,text="")
lAbEl.grid(column=1,row=8)
# Create a Entry widget for accepting the input from the user.
# Set the width to 30 and add justify center
#HOMEWORK

''''''''''''''''''''''''''''''''''''''''''''''''


'''''''''''Task 3: Function to do it all!'''''''''

# This function will accept input from the user, perform the search and display error
# We will also solve the errors that will occur when the user enters anything wrong

# def find():
 # check if the user enters an empty value, display an error
 # Post the error to a new label at row 6, column 1 with a red background

 # The else part has been partially done for you
 # Uncomment and walkthrough the code
#else:
 #data=covid.get_status_by_country_name(cname)
 # We are printing the data of confirmed cases with a light blue background and font 20

 #Label(text='Confirmed cases: '+str(data['confirmed']),font=20,bg="light blue").grid(row=9,column=1)

 # Can you do it for the rest of the data elements like total death and total recoveries

 # The number of total deaths should have background as red. Push it to row 10


 # The number of total recoveries should have background as white. Push it to row 11


''''''''''''''''''''''''''''''''''''''''''''''''

# Finally create a button that will invoke the Find function.
# Push it to row 7


main.geometry('900x600')
main.configure(bg="green")
main.mainloop()