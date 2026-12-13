# Program ID: G401
# Exercise Type: Game Objects!
# Project Components:
# - Open a window and set its background
# - Keep the window open until a quit event

# Original code starts below

# Lets get started with Pygames

''' Task 1:  Set the Window and Background '''

# Import Pygames and initialize it
import pygame
pygame.init()
# Uncomment the line and add width and height tuple
screen = pygame.display.set_mode([500,500])


''''''''''''''''''''''''''''''''''''''''''''''''''

''' Task 2: Making Pygame wait! '''
 
# create a variable called running.
# Set it to True
running=True
# Add a while loop that checks if running is true
while running:
 # Did the user click the window close button?
   for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

   screen.fill((67,97,169))
   pygame.draw.circle(screen,(32,7,255),(250,250),45)
   pygame.display.flip()