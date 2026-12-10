# Program ID: G202
# Exercise Type: Games on a Roll
# Tasks Included:
# - Task 1: Ask questions and check answers using dictionaries
# - Task 2: Roll three dice repeatedly
# - Task 3: Outline a capital-city quiz

# Original code starts below

# Mr.Bumblebee is planning events to promote the library.
# He needs your help in creating the program for these events.
''' Task 1: Quiz Me '''
print("****** Task 1: *******")
print()
# The first event planned by Mr.Bumblebee is a quiz.
# Here are the list of questions:
# Question 1: Ants move in a line because of their sense of _________
# Ans: Smell
# Question 2: Poisonous teeth of the snakes are called as __________
# Ans.Fangs
# Question 3: The saltiest water body in the world is _______ sea
# Ans. Dead
# Question 4: An octagon has ___________ sides
# Ans. 8
# Question 5: Sum of the angles of any triangle is _______
# Ans. 180
# Write a program using a dictionary to allow players to:
# Select a number which corresponds to a question
# Take the answer as the input from the user and check if it is correct.
# Allow the user to continue playing, till he/she types “Exit”
questions={1:"Ants move in a line because of their sense of _____",2:"Poisonous teeth of the snakes are called as _____",3:"he saltiest water body in the world is ____ sea",4:"An octagon has _ sides",5:"Sum of the angles of any triangle is ___"}
answers={1:"Smell",2:"Fangs",3:"Dead",4:"8",5:"180"}
while True:
 number=int(input("Enter a number between 1 to 5"))
 if number>=1 and number<=5:
   print(questions[number])
   print("Enter in Numericals when asked")
   answer=input("Enter the Answer")
   if answer==answers[number]:
    print("Correct")
   else:
    print("Wrong! The correct answer is ",answers[number])
    break
     
 else:
   print("You have not followed my instruction, You are out but you can always try again, I am Patient till now")
''' Task 2: Three Dice '''
print("****** Task 2: ******")
print()
# The next game that Mr.Bumblebee has planned is called "Three Dice". 
# The rules of the game is as follows:
# - Each dice has three sides each.
# - Each of  side of the dice has the number 1, 2 and 3 printed
# - A player rolls  all the three dice. On rolling
# - If he gets all three of the same number, the program displays "Rollzee"
# - If he gets two of the same number, the program display "Two of a kind"
# - If he gets one of each number, the program displays "One of a kind".
# The player gets to roll the dice as long as he wants.
# If he wants to quit the game, he needs to type "Exit"
# Mr. Bumblebee has written a part of the program. 
# He wants you to complete writing the code for the remaining elif statements.
# Uncomment the statements and complete the code.
import random
exitch=""
dice={"val1":0,"val2":0,"val3":0}
while exitch.lower()!="exit":
   print("Dice has been rolled")
   for i in dice:  # "Roll" the dice to get a random number between 1-3
    dice[i] = random.randint(1,3)
   if dice["val1"]==dice["val2"]==dice["val3"]:
     print("Rollzee")
   elif dice["val1"]!=dice["val2"]!=dice["val3"]:
     print("One of a kind")
   else:
     print("Two of a kind")
     
   exitch =input("Press enter to keep playing or type exit to stop playing: ")

''' Task 3: What's the capital? '''
print("****** Task 3: ******")
print()
# The final game of the community event is “Guess the Capital”.
# You have created a similar program in your earlier “if-else” lesson. 
# You can either change that program or use the list below to create a new program.
# Here is the list of the country and its capitals:
# India - New Delhi
# Afghanistan - Kabul
# Brazil - Brasilia
# Canada - Ottawa
# Indonesia - Jakarta
# Ireland - Dublin
# Netherlands - Amsterdam
# Norway - Oslo
# Turkey - Ankara
# Vietnam - Hanoi
# Mr.Bumblebee want you to create a game where :
# - A player has to guess the capital of the country
# - For each correct answer, the player gets one point
# - At the end of the game, the total score needs to be displayed



'''Awesome!! You have created some really interesting games.'''