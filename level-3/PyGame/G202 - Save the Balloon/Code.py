# Program ID: G202
# Exercise Type: Save the Balloon
# Project Components:
# - Configure the balloon, obstacles and scene
# - Draw the scene and handle mouse input
# - Animate the bird
# - Update positions and check collisions

# Original code starts below



# Have you ever seen a Helium balloon move up towards the sky?
# Imagine if the balloon could fly safe, escaping the obstacles.
# Lets create a similar game.
# The rules of the game are:
# - To keep the balloon in the air without hitting any:
#   -- bird
#   -- house  
#   -- tree
# To get the balloon to rise you need to press the mouse button
# If you do not press or release the mouse button the balloon will start to descend
# For every obstacle you avoid, you score a point.

'''Task 1:  Set the balloon and the obstacles'''
print("***** Task 1: ******") 
print()
# Import the pgzrun and random modules
# Set the WIDTH to 600 and HEIGHT t0 500
# Use the Actor class to create 
# - balloon at position 400,300
# - bird at a random x position between 800 and 1600 and y position between 10 and 190
# - house at a random x position between 800 and 1000 and y position at 400
# - tree at a random x position between 800 and 1000 and y position at 420
# Set the following global variables:
# - bird_up=True [Hint: used to check the position of the bird]
# - up=False [Hint: Used in a function to get the balloon to rise]
# - game_over=False [Hint: Used to check the status of the game]
# - score=0 [Hint: To keep a count of the score]
# - number_of_updates=0 [Hint: Used to get the bird to flap its wings]
# Note: Global variables can be used by accessed, both inside of functions and outside.
import pgzrun
import random
WIDTH = 600
HEIGHT = 500
score = 0 
balloon= Actor("balloon") 
bird= Actor("bird-up") 
not_a_house= Actor("house") 
sapling= Actor("tree")
balloon.pos=400,300
bird.pos=random.randint(800,1600),random.randint(10,190)
not_a_house.pos=random.randint(800,1000),400
sapling.pos=random.randint(800,1000),420
bird_up=True
number_of_updates=0
game_over=False
up=False
'''Task 2:  Get the functions ready'''
print("***** Task 2: ******") 
print()
# Write a function called draw() to 
# - Add the background image with the balloon 
# - Add obstacles. [Hint: Use draw()]
# Write a function called on_mouse_down() to get the balloon to rise when the mouse button is pressed.
# [Hint: 1. Set the global variable up  to True
#        2. Decrement the balloon.y value by 50]
# Write a function called on_mouse_up() to descend the balloon when the mouse button is in released state.
# [Hint: Set global variable up to False]
def draw():
  screen.blit("background",(0,0))
  if not game_over:
    balloon.draw()
    sapling.draw()
    not_a_house.draw()
    bird.draw()
    screen.draw.text("Score: " + str(score), color="white", topleft=(10, 10))
def on_mouse_down():
  global up
  up=True
  balloon.y=balloon.y-50
def on_mouse_up():
  global up
  up=False
  
'''Task 3:  Flappy'''
print("***** Task 3: ******") 
print()
# Write a function called flap() where if the variable:
# - bird_up is True, the bird.image is set to "bird_down" and bird_up is set to False
# - bird_up is False, the bird.image is set to “bird_up” and bird_up is set to True
def flap():
  global bird_up
  if bird_up:
    bird.image="bird-down"
    bird_up=False
  else:
    bird.image="bird-up"
    bird_up=True  

'''Task 4:  Get Set Go'''
print("***** Task 4: ******") 
print()
# Create the update() function where you
#  - Ensure that the bird, house, tree and balloon moves from right  to left on the screen
# - Get the balloon down by a pixel, if the game is not over and the mouse is not pressed
# - Set the game as over, if the balloon collides with any of the obstacles
# - Ensure that the score is displayed on the screen
# To get the program ready, write the command pgzrun.go() as the last line.
# Now you are all set to run the program.
def update():
  global score
  global game_over
  global number_of_updates
  if not game_over:
    if not up:
      balloon.y=balloon.y+1
  if bird.x>0:
    bird.x=bird.x-1
    if number_of_updates==9:
      flap()
      number_of_updates=0
    else:
      number_of_updates=number_of_updates+1
  else:
    bird.x=random.randint(800,1600)
    bird.y=random.randint(10,200)
    score=score+1
    number_of_updates=0
  if not_a_house.right>0:
    not_a_house.x=not_a_house.x-2
  else:
    not_a_house.x=random.randint(800,1600)
    score=score+1
  if sapling.right>0:
    sapling.x=not_a_house.x-2
  else:
    sapling.x=random.randint(800,1600)
    score=score+1  
  if balloon.top<0 or balloon.bottom>500:
    game_over=True
  if balloon.collidepoint(bird.x,bird.y) or balloon.collidepoint(not_a_house.x,not_a_house.y) or balloon.collidepoint(sapling.x,sapling.y):
    game_over=True
    quit()
  else:
    game_over=False

pgzrun.go()
''' Great!!  What a lovely game to save the balloon. '''
'''

def update():
  if keyboard.left:
    alien2.x=alien2.x-5
  elif keyboard.right:
    alien2.x=alien2.x+5
  elif keyboard.up:
    alien2.y=alien2.y-5
  elif keyboard.down:
    alien2.y=alien2.y+5
  var=alien2.colliderect(alien1)
  if alien1.collidepoint():
    alien1=Actor('cow-water')
    



'''