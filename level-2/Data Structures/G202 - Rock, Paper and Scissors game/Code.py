# Program ID: G202
# Exercise Type: Rock, Paper and Scissors game
# Tasks Included:
# - Task 1: Get the player's move
# - Task 2: Generate the computer's move
# - Task 3: Report the round result
# - Task 4: Repeat the game and track rounds

# Original code starts below

import random
# You just watched the video about the game "Rock, Paper, Scissors".
# Based on the rules of the game, you need to complete the following tasks to develop the game by creating functions to:
# - Task 1: Get the player's choice
# - Task 2: Get the computer's choice
# - Task 3: Display the game details
# - Task 4: Keep a tap of the four rounds of the game

'''Task 1: Create a function for player’s choice'''
print("***** Task 1: *****")
print()
# Write a function that asks the player to input 'rock'(r), paper(p) or scissors(s)
# The player's choice should be returned by the function
def player():
  play=input("Enter R for Rock\nEnter P for Paper\nEnter S for Scissors")
  play=play.lower()
  if play in ["r","p","s"]:
    return play
  else:
    print("Please try again")
    return player()

'''Task 2: Create a function to get the computer's choice'''
print("***** Task 2: *****")
print()
# Write a function that picks a choice for the computer and returns the same.
# Hint: Use a list for the choice and the random.choice() function
def computer():
  choices=["r","p","s"]
  comp=random.choice(choices)
  return comp
  



'''Task 3: Create a function to displays the game details'''
print("***** Task 3: *****")
print()
# Write a function that starts the game by taking the player's choice and displays the computer's choice.
# - If the player's choice and the computer's choice are the same, then it's a tie and no one scores
# - If the player's choice is "rock" and computer's choice is "scissors", then player scores a point
# - If player's choice is "paper" and computer's choice is "rock", then player scores a point
# - If player's choice is "scissors" and computer's choice is "paper", then player scores a point
# Hint: Use global variables to keep the score for the player and computer
users=0
laps=0
def round():
  global users,laps
  user=player()
  laptop=computer()
  print("Player's Choice is",user)
  print("Computer's Choice is",laptop)
  if user==laptop:
    print("It's a tie")
  elif (user=="r" and laptop=="s") or (user=="s" and laptop=="p") or (user=="p" and laptop=="r"):
    print("Player Wins")
    users=users+1
  else:
    print("Computer Wins")
    laps=laps+1
  print("Player score is",users)
  print("Computer score is",laps)

'''Task 4: Create a function to keep a tab on the rounds of the game'''
print("***** Task 4: *****")
print()
# The game should be played for four rounds.
# Write a function for the maingame, which keeps a count of the number rounds.
# For each of the rounds it should call the function that displays the game details (i.e. the function you create in task 3)
# At the end of the four rounds, the player and computer's total should be displayed. 
# The function should also check if the player wants to play the game again or not
while True:
  for i in range(4):
    round()
  y_n=input("Do You want to continue\nY for yes\nN for no")
  y_n=y_n.lower()
  if y_n=="n":
    break









  
  


'''Awesome!! The game you have developed is brilliant!! Way to go!!'''