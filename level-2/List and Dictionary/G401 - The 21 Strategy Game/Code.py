# Program ID: G401
# Exercise Type: The 21 Strategy Game
# Tasks Included:
# - Task 1: Ask the player for a name
# - Task 2: Play the number game by adding turns to a shared total

# Original code starts below

# Mr.Cluey wants to create a game that he can play with the computer. 
# The rules of the game are:
# - It is a 2 player game- Computer vs The user. 
# - The code chooses who plays first. 
# - (Hint: Use the random.randint() function to choose the player)
# - Each player gets to choose a number between 1 and 3(both numbers inclusive)
# - This number gets added to a total count.
# - Whichever player reaches the total 21 first, loses the game.
# - For the computer, you need to generate the number between 1 and 3, using the random.randint() function
# - Note: Use dictionaries and functions for efficient coding
# He wants you to develop the game.
# The main tasks for the game development are:
# - Task 1: Write a function that returns the player name to start the game
# - Task 2: Create main program for the game  
# Let's get started
#Step1: importing modules
#step 2: Enter your Name
#step 3: tot=0
#step 4: while tot<21
#step 5: input the number from player if user input 1,2,3
#step 6: add input to tot
#step 7: if tot >=21 :print computer wins break 
#step 8: else: random number for computer
#step 9: add random number to tot
#step 10: if tot >=21 :print player wins break 
'''Task 1: Create a function that returns the player name'''
print("***** Task 1: *****")
print()
# Create the function to return the first player details (use random.randint())
import random
name=input("Enter Your Name")
tot=0
while tot<=21:
  number=int(input("Enter a number, 1 or 2 or 3"))
  if number in [1,2,3]:
    tot=tot+number
    if tot<21:
      random_number=random.randint(1,3)
      print(random_number,"is the computer choice")
      tot=tot+random_number
      print(tot,"is the current total")
      if tot>=21:
        print(name,"Wins")
        break
    else:
      print("Computer Wins")
      break
  else:
    print("The number entered is not 1 or 2 or 3, Try Again")
    break
    

'''Task 2: Create the main program of the game'''
print("***** Task 2: *****")
print()
# Using the rules provided, write the code to develop the rest of the game.

'''Awesome!! That was a fantastic game you developed! Way to go!!'''
