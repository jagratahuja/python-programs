# Program ID: G303
# Exercise Type: Dragon-O-Castle
# Tasks Included:
# - Task 1: Outline the door game's rules
# - Task 2: Choose doors and respond to randomized encounters

# Original code starts below

# In the previous two projects you have successfully got the aliens under control. 
# Now you have to develop a simple game to play against a dragon. 
# Ready to take a look at the rules of the game. 

'''Task 1: Rules of the Game '''
print("***** Task 1: *****")
print("Algorithm (in comments)")
print()
# You are now in the land of reptiles and dragons, and have reached the Dragon-O-Castle. You have four doors (1,2,3,4) to enter:
# Door 1 - You enter a room full of treasure. You have got all the treasure and so the game gets over.
# Door 2 - The door opens and a huge giant knocks you down. You lose and the game gets over)
# Door 3 - You go into the room and find a sleeping dragon. You have two choices. You  can either:
#  1- Try to steal some of the dragon's diamonds. In this case the dragon wakes up and eats you. You lose and the game is over.
#  2. Try to escape from the dragon and exit. You win and the game is over
# Door 4 - You enter a room with an Egyptian Prince. He asks you to guess what number he is thinking of, between 1 and 15. 
#  -  If you guess correctly you are let free and the game gets over. 
#  -  If you guess wrong, you are put in a prison and the game gets over.
# Using the rules provided above about the game write the algorithm (as comments)



'''Task 2: All in the Game '''
print("***** Task 2: *****")
print()
# Using the algorithm/flowchart you have created, write the program for the development.
# Here are some hints that will help:
# - Hint 1: Use the if-elif statement
# - Hint 2: Use the random module, where appropriate

import random
print("*** You have entered 'DRAGON-O-CASTLE'!! ***")
door= int(input("Which door do you want to enter?\n Door 1 \n Door 2 \n Door 3 \n Door 4\n Enter the door number(1,2,3,4): "))
x= True
while x:
  if door==1:
    print()
    print("You have entered a room full of treasure. You have got all the treasure! \nHooray! You have won!!")
    break
  elif door==2:
    print()
    print("Oh no! You have been hit by a giant rock! \n*** GAME OVER! ***")
    break
  elif door==3:
    print()
    print("You have entered the room where the dragon is sleeping!")
    choice= int(input("What do you want to do? \n 1. Steal the Dragons diamonds \n 2. Escape from the Dragon and exit\n Enter your choice number (1,2): "))
    if choice==1:
      print()
      print("Oh no! The Dragon has woken up and eaten you!! Don't be greedy! Safety first! \n*** GAME OVER! ***")
      break
    elif choice==2:
      print()
      print("You have escaped!! Not bad!\n *** YOU WIN!! ***")
      break
    else:
      print("Wrong Choice!")
      break
  elif door==4:
    print()
    print("You are in a room with an Egyptian Prince!")
    r= random.randrange(1,15)
    num= int(input("The Prince is thinking of a number between 1 and 15! Guess it! \n"))
    if num<1 or num>15:
      print("Wrong Choice")
      break
    elif num!=r:
      print("Shoot! You have guessed the wrong number!! You are now in prison! \n *** GAME OVER! ***")
      break
    else:
      print("Bingo! That is the right number! You have escaped!! \n *** YOU WIN ***")
      break
  else:
    print("Wrong Choice")
    x= False

'''Brilliant!! You have mastered the use of loops!! Great job!! '''
