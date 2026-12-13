# Program ID: G203
# Exercise Type: Happy Garden (Unsolved)
# Project Components:
# - Plan the imports
# - Set out the global game settings
# - Plan actors and helper functions
# - Plan the screen drawing
# - Outline the frame update

# Original code starts below

# Do you have a garden at home?
# What is the best part of a garden that you like?
# Imagine if you could create a game, which handles the well being of plants.
# So let's get started. 
# The key purpose of this game is to help a flower loving cow keep the plants watered.
# You need to ensure that you move the cow towards a wilted plant and water them.
# You have a total of 10 seconds to complete the task of watering all the wilted flowers.

'''Task 1: Import the modules'''
print("***** Task 1: ******") 
print()
# You need to import the following modules:
# random - To use the randint() function to get the coordinates for placing the wilted flowers
# time- To keep track of how long it takes to water the plants using the clock.schedule() function 
# pgzrun - To ensure the Pygame zero program runs


'''Task 2: Declare the global variables'''
print("***** Task 2: ******") 
print()
# Define the following variables that will be used throughout the game:
# - game_over - Set it to False
# - flower_collision - Set it to False
# - flowers[] - List to store all the flowers created randomly  
# - game_over gives you the status of the game
# - flower_collision detects if the cow reached the wilted flower
# Set the WIDTH and HEIGHT variable to set the size of the screen


'''Task 3: Set the actors and functions'''
print("***** Task 3: ******") 
print()
# Set the cow in an initial position of 100,350
# Create a time_up function that sets game_over variable to True
# When do you think this function will be used? 
# Create a pic_reset function to reset the cow's image to "cow"
# Why do you think we need the pic_reset() function? 
# Write a function to create the wilted flowers and randomly place them in the garden.
# Note: Each time a new wilted flower is created, it needs to be appended to the flower list.


'''Task 4: Draw the actors'''
print("***** Task 4: ******") 
print()
# Create the draw() function and within it:
# - Set the background to a garden [Hint: Use the garden.png image]
# - Draw five wilted flowers by invoking the function to create a wilted flower within a for loop.
#   The screen needs to be filled with lime green 
#   The text "Game Over" needs to be displayed if the game is over 
#  [Hint: Use the if condition to check if game is over]


'''Task 5: Get the update'''
print("***** Task 5: ******") 
print()
# Write the update() function and within it:
# Capture the arrow key presses and move the cow by five pixels on each keypress 
# [Hint: To increase or decrease the pixel count adjust the x and y coordinates]
# Check if the cow has reached the wilted flower and if yes:
# - Set the cow image to "cow-water"
# - Set the flower image to "flower"
# Invoke the pic_reset() function after 3 seconds [Hint:Use clock.schedule()]
# What is the need of performing the above tasks? 
# Remember to call the time_up function after ten seconds.  
# [Note: This function needs to be called outside the update() function]
# Your game is ready to run!!


'''Brilliant!!   That's a lovely blooming garden!'''