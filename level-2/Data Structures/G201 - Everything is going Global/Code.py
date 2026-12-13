# Program ID: G201
# Exercise Type: Everything is going Global
# Tasks Included:
# - Task 1: Compare local and global names
# - Task 2: Track a running balance across function calls
# - Task 3: Review the game prompt about scope

# Original code starts below

# # # Mr.Cluey is ready to develop his next game with your help.
# # # But before starting, he wants to know the difference between local and global variables.
# # # Do you know the difference? 
# # def fun():
# #   # global a
# #   a="fun"
# # fun()
# # print(a)
# colorset = {"Yellow", "Orange", "Black"}
# print(colorset[1])
 
'''Task 1: Local vs Global'''
print("****** Task 1: ******")
print()
# Uncomment the statement below and click Run
ctot=100
#Function to increment ctot values
def calc():
 global ctot # global keyword is used to create a global variable
 ctot=ctot+50
#Function to display value of ctot after 4 iterations   
def letscalculate():  
 calcround = 1
 for i in range(1,5):
      print("Calculation Round:",i)      
      print("ctot value is: ",ctot) #Accessing ctot outside the scope of the function calc()
      print()
      calc()      
      calcround=calcround + 1 
#Call the function
letscalculate() 
# What did you observe?
# The global keyword is used to declare a global variable.
# In the code you executed:
# - ptot and ctot are global variables
# - The variables can be accessed outside the scope of the function calc()
# Global variables are extensively used in programs for example to keep the score in games.

'''Task 2: Lets get global'''
print("****** Task 2: ******")
print()
# Create a program that:
# - Declares a global variable called balance, and assign a value to it
# - Write a function that :
# --> Takes an input value from the user and adds it to the balance. 
# --> Displays the updated balance value
# - Use a for loop, to call the function thrice.
tot=0
def bal():
  balance=int(input("Enter a number"))
  global tot
  tot=tot+balance
  print(tot)
for i in range(3):
  bal()
'''Task 3:  What's this game?'''
print("****** Task 3: ******")
print()
# Have you heard of the game Rock-Paper-Scissor? 
# Here is the link that explains the game. Take a look: https://www.youtube.com/watch?v=2dsHuU10udY

'''Great!! Good going with global variables. You are ready to get to your next task.'''
