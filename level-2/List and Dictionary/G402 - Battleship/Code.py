# Program ID: G402
# Exercise Type: Battleship
# Tasks Included:
# - Task 1: Build and print the game grid
# - Task 2: Randomly place a target
# - Task 3: Compare the player's guesses with the target and reveal it

# Original code starts below

# Battleship is a classic two player game where players try to sink their opponent's navy ships. 
# Let us create a simple battleship game where the rules are:
# - Create a 5x5 grid( i.e. grid or board consisting of 5 columns and 5 rows) 
# - The board can be a list(of columns and rows) consisting of 0's
# - The battleship is to be placed somewhere in this grid, which is not known to the player.
# - You  give the player four chances to guess the row and column of the battleship position. 
# - The player can guess between values 0 and 4 for the rows and columns.
# - If the player guesses it, then he wins else he loses.
# - Your program should show the position of the ship as an "X" on the board everytime the player guesses.
# -  Hint: listname[row][column] can be used to  place “ X “ in the board
# - The player should be warned if their row or column value is out of range

'''Task 1: Create the battleship game grid'''
print("****** Task 1: *****")
print()
# The grid has been created for you.
# Uncomment the statement below and click Run.
##Create the 5x5 grid/board
import random
board = []
for x in range(0,5):
 board.append(["O"] * 5)
def board_print(board):
 for row in board:
   print (" ".join(row))

print ("Let's play Battleship!")
board_print(board)
'''Task 2: Generate the position of the battleship'''
print("****** Task 2: *****")
print()
# Create two functions to generate the row and column values.
# These are the values which gives the position of the battleship
# The player should not know of these values
# Hint: Use the random.randint() function to generate a row value and column value
columns=random.randint(1,5)
rows=random.randint(1,5)
for i in range(3):
  columnsc=int(input("Please enter your guessed choice of columns"))
  rowsc=int(input("Please enter your guessed choice of row"))
  if columnsc==columns and rowsc==rows:
    print("You guessed it correct")
    break
  else:
    print("Try Again")
board[columns-1][rows-1]="X"
board_print(board)
print("The X is the correct answer")
'''Task 3: Get the player to guess the battleship position'''
print("****** Task 3: *****")
print()
# Write the rest of the program based on the rules shared. Remember:
# - Player gets four  chances to guess the position
# - Based on the guess, display appropriate messages for:
#  1. Correct position
#  2. Out of range position
#  3. Exhausting all three chances


'''Brilliant!! What a lovely and thrilling Battleship game! Kudos!''' 
