# Program ID: G501
# Exercise Type: Importing and Displaying Definitions (Unsolved)
# Tasks Included:
# - Task 1: Examine the dictionary data file
# - Task 2: Plan its JSON import
# - Task 3: Plan how to display a definition
# - Task 4: Plan how to display the definition of a selected word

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

#This imports the JSON module to your Program. Now your program has the capabilities to read json files


#We will now create a simple variable to store the contents of JSON file into a variable called as Data.
#uncomment the below line to read the JSON file and store it into a variable as a list

#data = json.load(open("data.json"))

#Now that we have created a variable as data and storing JSON file into, let's print and see what gets printed

#Task 3- Reading from the JSON and Printing it

#Can you print your JSON data in Python now?
#Hint: You have stored your data, can you try printing the variable?



#Can you see the fast moving letters?
#Can you observe your dictionary being printed?

#Task 4

#Now you know how to print your entire dictionary, can you print the description of a word from it?
#Hint: Try to see how word is located in the JSON file
