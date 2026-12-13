# Program ID: G301
# Exercise Type: Alien Invasion Save the Earth
# Tasks Included:
# - Task 1: Outline the number-guessing game
# - Task 2: Guess the hidden number as the alien count grows

# Original code starts below

# Astro aliens are invading the Earth and you have a chance to stop them. But the greatest threat is that these aliens multiply very fast.
# You have to create a defence program that protects the Earth. 
# To defeat the aliens, the player has to guess the buzzword.
# If the player guesses the buzzword before the aliens outnumber the humans on earth, you would have saved the Earth.
# If the player guesses the password wrong the aliens will multiply exponentially.
# Ready to get started.

'''Task 1: Let's get the algorithm'''
print("***** Task 1: *****")
print("Algorithm (in comments)")
print()
# To help you write the program, we have the flowchart of the program created. 
# Use the flowchart and the hints given below to get started with your project.
# Hints: 
# - Use the exponent operator(**) to get the exponential growth of the aliens
# - Use the while loop to check the buzzword
# - Use the if statement to check the conditions
# - Decide on a password (for example:”stopaliens”)
# To begin with, create the algorithm using the flowchart and hints provided.
# The first three steps of the algorithm have been written. Go ahead and complete it. Remember to comment each algorithm step
# Step 1: Create a variable to calculate the number of aliens who have invaded. For ex:alien=10
# Step 2: Display the instructions for the player
# Step 3: Get the player to enter the buzzword


'''Task 2: Let's get the algorithm'''
print("***** Task 2: *****")
print()
# Using the algorithm you have created in the previous task, write the program to control alien invasion .
# Ensure you include comments so that one can understand the logical flow of the program.

import random
alien = 10
number=random.randint(1,16)

print("In this game there are aliens attaking our earth to stop them there will be a code which you must guess. If you get the code right you will have saved earth, but if you get it wrong they will multiply exponentially. Are you ready? Lets go!!!")

word = ''
while number != word :
  word = input("Please type the secret number you guessed between 1 to 15: ")
  if number == word :
    print("Hurray we have conquered!!!")
  elif number != word :
    alien = alien ** 2
    print("The number of aliens are",alien)
    if alien >= 80000000000000000000000000000000000000000000000000000000000000 :
      print("Oh no. We have lost.")
      print("The number was",number)
      break


'''Fantastic!! You have successfully developed a simple game on averting alien invasion. Way to go!!'''