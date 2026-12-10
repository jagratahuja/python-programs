# Program ID: G201
# Exercise Type: Coin Collector
# Project Components:
# - Set up the playing field and starting positions
# - Draw the actors and score
# - Move the player, collect coins and end play on a timer

# Original code starts below

# Have you ever had a piggy bank?
# Imagine creating a game where:
# A fox collects coins that are randomly placed
# For each coin collected your score increases by 10
# Let's get started

'''Task 1:  Set the playground'''
print("***** Task 1: ******") 
print()
# Import the pgzrun and random modules
# Set the WIDTH and HEIGHT variables to 400
# Create a variable score and initialize it to 0
# Create a boolean variable called game_over that keeps a tab on the status of the game.
# Set the game_over variable to False
# Use the Actor class to create the fox and coin sprites.
# Place the:
# - fox sprite at coordinate position 100,100
# - coin sprite at coordinate position 200,200
import pgzrun
import random
WIDTH = 400
HEIGHT = 400
score = 0
alien1 = Actor("coin")
alien2 = Actor("fox")
alien1.pos=200,200
alien2.pos=100,100
game_over=False
'''Task 2:  Get the Actors'''
print("***** Task 2: ******") 
print()
# Use draw() function to:
# - Set the background of the screen to limegreen [Hint: Use screen.fill()]
# - Load the fox and coin sprite [Hint: Use draw()]
# - Display the score [Hint: Use screen.draw.text()]
# If the game is over:
# - Set the background color to cyan
# - Display the final score 
def draw():
    screen.fill("limegreen")
    alien1.draw()
    alien2.draw()
    screen.draw.text("Score: " + str(score), color="white", topleft=(10, 10))
    if game_over:
      screen.fill("cyan")
      screen.draw.text("Final Score: " + str(score), color="white", topleft=(10, 10))

'''Task 3:  Ready to Play'''
print("***** Task 3: ******") 
print()
# Write a function 
# - to place the coin randomly
# - set the game_over variable to true
# Use the update function to 
# - Obtain the keyboard presses and 
# - Move the fox by 2 pixel each time the key is pressed
# Set the game to play for 20 seconds. [Hint: clock.schedule(time_up,20.0)
# Call the function to place the coin
# Ensure your last line of the program is pgzrun.go()
def place():
  alien1.x=random.randint(100,300)
  alien1.y=random.randint(100,300)
def time_up():
  global game_over
  game_over=True
def update():
  global score
  if keyboard.left:
    alien2.x=alien2.x-2
  elif keyboard.right:
    alien2.x=alien2.x+2
  elif keyboard.up:
    alien2.y=alien2.y-2
  elif keyboard.down:
    alien2.y=alien2.y+2
  var=alien2.colliderect(alien1)
  if var==True:
    score=score+10
    place()
clock.schedule(time_up,20.1)
place()


pgzrun.go()
''' Awesome!! That's a brilliant game you have developed. '''
