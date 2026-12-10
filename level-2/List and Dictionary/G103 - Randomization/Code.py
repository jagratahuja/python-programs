# Program ID: G103
# Exercise Type: Randomization
# Tasks Included:
# - Task 1: Combine random values and the current year to produce an identifier
# - Task 2: Pick a clue and check the player's guess
# - Task 3: Accept inventory entries while checking for duplicates

# Original code starts below

# Mr.Beaver is very impressed with your Python programming skills.
# He has decided to streamline his work and requires your assistance.
# All set to get started.
'''Task 1: Unique Identifier'''
print("****** Task 1: ******")
print()
# Mr.Beaver's poultry business is doing very well.
# He now realizes that he needs to create a unique ID for each of the livestock in his farm.
# He wants you to create a program where the ID generated will have:
# - The current year
# - A random selection of colour code [Colour codes to be used are:red,blue,pink,yellow]
#- A randomly generated number between 1 and 100
# - A random selection of special characters (Special characters to be used are: $,#,@,!) 
# Here are some hints: 
# Hint 1:  Use the datetime and random modules, after importing them in your program
# Hint 2: Use the yearmethod (in datetime module) to get the year
# Hint 3: Use random.choice() function to randomize colours & special characters
# Hint 4: Use list for colour code and special characters
# Hint 5: Use the str() function to convert an integer to string where appropriate. For example: 
#i=10
#print( str(i))
import datetime
import random
year=datetime.datetime.now().year
print(year)
colors=["pink","green","blue","red","yellow","black","white","grey","orange"]
color=random.choice(colors)
number=random.randint(1,100)
special=["!","@",'#','£','$','%','']
character=random.choice(special)
answer=color+str(number)+str(year)+character
print(answer)
''' Task 2: Guess the Word '''
print("****** Task 2: ******")
print()
# Mr.Beaver's family has a weekly Friday night game that they play. The game Mr.Beaver is organising for this Friday is "Guess the Word".
# The rule of the game is as follows:
# - A random word from a list is chosen.
# - A clue for the word is shared with the player
# - If the guess is correct, display "Awesome, you got it right".
# - If the guess is incorrect, display "Better luck next time".
# - The player can keep playing, till he types "exit"
# Ready to assist Mr.Beaver in creating the program
# Here are the words and the clues:
# 1. Has four legs but can't walk - table
# 2. It is a building that has the maximum number of books - library
# 3. It can increase and decrease without moving - temperature
# 4. It has a ring but no fingers - Telephone
clues=["Has four legs but can't walk","It is a building that has the maximum number of books","It can increase and decrease without moving","It has a ring but no fingers","People buy me to eat but never eat me","I am never alive and I have 5 fingers","I can fly but I have no wings, I can cry but I have no Eyes","You can hold me in your hand and yet I can fill the entire room"]
answer=["Table","Library","Temperature","Telephone","Plate","Handgloves","Cloud","Bulb"]
while True:
  number=random.randint(0,7)
  print(clues[number])
  user_answer=input("Write the Answer")
  if user_answer.title()==answer[number]:
    print("Awesome, you got it right")
  else:
    print("Better luck next time")
  continue_=input("Do you want to continue\nType Yes or No")
  if continue_.title()=="Yes":
    continue
  else:
    break
    
  




''' Task 3: Duplicate or not '''
print("****** Task 3: ******")
print()
# Mr.Beaver has an initial list of furnitures to buy and is still adding to the list
# To avoid duplication, he wants you to write a program that detects if the item already exists in the list  
# If the item exists, display a message saying "Item exists"
# If the item does not exist, append the item to the list and display the entire list
# The existing list has the following items:  tables, chairs, bed, dresser
items=["Tables", "Chairs", "Bed", "Dresser"]
Question=1
while Question==1:
  item_added=input("Enter the item you want to add: ")
  item_added=item_added.title()
  x=0
  for i in items:
   if i==item_added:
     x=1
   else:
     x=0
  if x==1:
    print("Item exists")
  else:
    print("Item does not exist") 
    items.append(item_added)
  print("Here is the list of items:\n",items)
  Question=int(input("Do you want to continue?\n 1 for yes \n 2 for no"))














'''Brilliant! You have efficiently used the random and datetime modules with lists. Great work!'''
