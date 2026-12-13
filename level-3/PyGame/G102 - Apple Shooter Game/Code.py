# Program ID: G102
# Exercise Type: Apple Shooter Game
# Project Components:
# - Place and draw fruit targets
# - Handle mouse clicks and relocate hit targets
# - Keep score during play

# Original code starts below

import pgzrun
import random

WIDTH = 350
HEIGHT = 300
score = 0
alien1 = Actor("apple")
alien2 = Actor("orange")


def draw():
    screen.clear()
    alien1.draw()
    alien2.draw()
    screen.draw.text("Score: " + str(score), color="white", topleft=(10, 10))


def fruit1():
    alien1.x = random.randint(0, 180)
    alien1.y = random.randint(0, 180)


def fruit2():
    alien2.x = random.randint(45, 225)
    alien2.y = random.randint(45, 225)


def on_mouse_down(pos):
    global score
    if alien1.collidepoint(pos) or alien2.collidepoint(pos):
      score=score+1
      print("Good Shot")
      fruit1()
      fruit2()
    else:
      print("Score: ",score)
      quit()
fruit1()
fruit2()

pgzrun.go()
''' Task 3:  What's the score? '''
print("***** Task 3: *****")
print()
# Create the on_mouse_down() function to capture the click and update the score.
# If the apple is clicked, the
# - score is increased by one and
# - fruits are again randomly placed in new positions
# If clicking the apple is missed the
# - Score scored so far is displayed and
# - Game ends [Hint: Use the quit() function]
''' Great!!  What an awesome game you have created!! Kudos! '''
