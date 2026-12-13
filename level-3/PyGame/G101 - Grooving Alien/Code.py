# Program ID: G101
# Exercise Type: Grooving Alien
# Project Components:
# - Configure the window and background
# - Create and draw an alien sprite
# - Position the alien
# - Move it in the update loop and wrap it at the edge

# Original code starts below


# Have you ever played any arcade /video games? 
# Which of the arcade/video games is your favourite? 
# Imagine if you could create similar games. Exciting isnt it?
# Let's get started

''' Task 1:  Set the Window and Background '''
print("***** Task 1: *****")
print()
# Pygame Zero is one of the most widely used package for building games in Python.
# In order to use Pygame zero in our game, we need pgzrun module
# To begin, you first need to:
# - Import the pgzrun module
# - Create a window
# - Set the background using the draw() function
# Uncomment the statement below and click Run

import pgzrun
WIDTH = 350
HEIGHT = 300
alien = Actor('alien')
alien.topleft=10,100
def draw():
  screen.fill((0, 0, 72))
  alien.draw()
def update():
  alien.left += 2
  if alien.left > WIDTH:
      alien.left = 10


# What did you observe?
# WIDTH and HEIGHT variables are used to set the width and height of your game window. 
# The WIDTH and HEIGHT should be in upper case as they are predefined.
# draw() a predefined function is used to draw or place any graphic on the screen.
# Within the draw()function, you call the screen.fill() to fill the screen with a colour
# To ensure that your Pygame Zero program runs properly the:
# First line of your program should be import pgzrun
# Your code should end with pgzrun.go()

''' Task 2:  Add an alien '''
print("***** Task 2: *****")
print()
# Let us now place a sprite (image), which is a  2-dimensional image, on the screen.
# To do so, we have created a folder called images, within which you will find a sprite called alien.png
# To draw/place the alien sprite, we will use a built-in class called Actor .
# The Actor class automatically loads the sprite at the specified position.
# Copy the code given below and paste it after the line where you have specified the height of the window.
# Uncomment the statement after pasting.



# Inside the draw() function, after the screen.fill() code, type alien.draw().
# The alien.draw() function draws the alien to the screen at position specified(i.e. 100,50).

''' Task 3: Alien Position '''
print("***** Task 3: *****")
print()
# Before we get the alien moving, you need to understand the different positional attribute of an image.
# On assigning a new value to one of the position attributes, the image will be moved.
# Lets try it.
# Delete the code alien.pos = 100, 56 and instead type alien.topright=100,0
# You will notice that the alien is positioned so its top right is set to 100,0.
# Now try the following, one at a time, and observe the alien position:

# alien.center=150,100
# alien.midright=200,150
  
 
''' Task 4: Get the alien Moving '''
print("***** Task 4: *****")
print()
# To begin with, set the alien position to topleft at coordinates 10,100.
# Copy the code given below and paste it after the draw() function.
# Uncomment the statements after pasting it.
def update():
  alien.left += 2
  if alien.left > WIDTH:
      alien.left = 10

# Pygame Zero calls the built in update() function once every frame. 
# You will notice that within the update function:
# The alien will move  a small number of pixels every frame, thus making it slide across the screen. 
# Once it slides off the right-hand side of the screen, we reset it back to the left.


''' Great!!  You have made a great start with game development in pygame Zero '''

pgzrun.go() 