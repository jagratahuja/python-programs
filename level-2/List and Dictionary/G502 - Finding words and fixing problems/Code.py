# Program ID: G502
# Exercise Type: Finding words and fixing problems
# Tasks Included:
# - Task 1: Examine the dictionary data file
# - Task 2: Load JSON and look for an exact word
# - Task 3: Call a helper to find similar matches
# - Task 4: Display an exact definition or offer alternative spellings

# Original code starts below

#In this module we will learn to import and use 
#Check the data.json file
#JSON stands for JavaScript Object Notation.

#TASK 1-Exploring the JSON File

#What do you observe? Can you find alot of texts?
#Can you find the words and their definitions?

#Go to the JSON file
#Press ctrl+f
#Try finding the word of your choice

#SAMPLE-  "administration": ["The management or direction of the affairs of a public or private office, business or organization."]

#Task 2-Understanding how JSON works and Importing

#Can you observe the word and it's definations 
#In order to use this file, we need to import it
#Uncomment the lines below to load the files

import json

from difflib import get_close_matches

#This imports the JSON module to your Program. Now your program has the capabilities to read json files
data = json.load(open("data.json"))
name=input("Enter the word you want to search")
if name in data:
  print(data[name])
else:
  print("The word you searched for is not available")
  close=get_close_matches(name, data.keys())
  for i in close:
    print("Did You Mean",i)
    yorn=input("Yes or No")
    if yorn.lower()=="yes":
      print(data[i])
      break
  else:
    print("Word Not Found, Try Again")

#Now that we have created a variable as data and storing JSON file into, let's print and see what gets printed

#Task 3- Reading from the JSON and Printing it

#Can you print your JSON data in Python now?
#Hint: You have stored your data, can you try printing the variable?
from difflib import get_close_matches
get_close_matches(name, data.keys())


#Can you see the fast moving letters?
#Can you observe your dictionary being printed?

#Task 4

#Now you know how to print your entire dictionary, can you print the description of a word from it?
#Hint: Try to see how word is located in the JSON file
