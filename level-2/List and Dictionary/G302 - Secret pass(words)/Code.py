# Program ID: G302
# Exercise Type: Secret pass(words)
# Tasks Included:
# - Task 1: Generate a sample password from randomly selected parts
# - Task 2: Guess a hidden word with a limited number of lives
# - Task 3: Look up a personality description by birth month

# Original code starts below


# Mr.Beaver has created a new security vault in his Gym.
# He wants you to create a "Password Picker" program to assign passwords for the users.
# Ready to start.
import random
'''Task 1: Password Picker'''
print("***** Task 1: ******")
print()
# In one of your previous lessons, you have created passwords using a simple character combination.
# Now write a program that generates a password from
# - A list of adjectives
# - A list of Nouns
# - A list of Special Characters
# - Random numbers between 0 and 100
number=random.randint(0,100)
nouns=["man", "woman", "teacher", "John", "Mary", "home", "office", "town", "countryside", "America", "table", "car", "banana", "money", "music", "love", "dog", "monkey"]
adj=["accountant",
      "acquainted",
      "acute",
      "addicting",
      "addictive",
      "adjustable",
      "admired",
      "adult",
      "adverse",
      "advised",
      "aerosol",
      "afraid",
      "aggravated",
      "aggressive",
      "agreeable",
      "alienate",
      "aligned",
      "all-round",
      "alleged",
      "almond",
      "alright",
      "altruistic",
      "ambient",
      "ambivalent",
      "amiable",
      "amino",
      "amorphous",
      "amused",
      "anatomical"]
special=["`","~","#","!","@","£","$","%","^","*",":",";","<",">","/","?"]
password=random.choice(nouns)+random.choice(adj)+random.choice(special)+str(number)
print(password)
'''"Task 2: Seven Lives'''
print("***** Task 2: ******")
print()
# Mr.Beaver wants you to create a game to entertain the kids in the community.
# You decide to create a game called “Seven lives”. The rules of the game are:
# - Your game shows a secret word with its letters replaced by "?"
# - The player needs to guess the letters of the word, one at a time.
# - If the letter is guessed correctly, the question mark is replaced with the letter.
# - You will be given seven lives at the start of the game. For every incorrect guess you lose one life.
# - The game ends once you have guessed the word correctly or have no lives left.
# - Note: The secret word should only be 5 letter long
# Write a program to create the game.
# Here are some hints to create the program:
# - Create two lists: one to store secret words, one to store the clue, which is made of question marks
# - Use the random module to select a word from a list of secret words.
# - Build a loop to check the player's guesses
# - Create a function (you can call it check_question()) that checks the number of question marks that are left in the clues list. The function must return true if there are still question marks left in the clues list.
# - Create a function to update the clue as it is revealed
# To start with you can use the following secret word: plate, angel, eight, thorn, phone, music
# The initial part of the program has been created. Uncomment the statements and complete the program.
secret=["plate","camel","angel","sheep","eight","zebra","thorn","shark","phone","mouse","music","rhino","hyena","panda","llama","sloth","admit","actor","whale","tiger","adult","otter","later","above"]
question=["?","?","?","?","?" ]
word=random.choice(secret)
lives=7
while lives>0:
 print(question)
 word_given=input("Guess a letter")
 if word_given in word:
   for i in range(len(word)):
     if word_given==word[i]:
       question[i]=word_given
 else:
   lives=lives-1
   print("The lives left are",lives)
 if "?" in question:
   continue
 else:
   print('Congratulations')
   break
'''Task 3: Personality Traits'''
print("***** Task 3: ******")
print()
# Do you know based on your birthday month tell a lot about your personality?
# Mr.Beaver wants you to create a program that displays  the personality traits based on the birthday month
# Here are the list of the birthday and the traits
# - January: Bold and Alert
# - February: Lucky and Loyal
# - March: Naughty and Genius
# - April: Caring and Strong
# - May: Affectionate and Practical
# - June: Hard-working and Curious
# - July: Adventurous and Honest
# - August: Active and Intelligent
# - September: Sensitive and Sharp
# - October: Friendly and Helpful
# - November: Creative and Smart
# - December: Confident and Freedom loving
# Write a program that:
# - Creates a dictionary of the birthday month as the key and the traits as the values
# - Takes the birthday month as input from the user
# - Returns the characteristics particular to that month
birthmonth={"1":"Bold and Alert",
         "2":"Lucky and Loyal",
         "3": "Naughty and Genius",
         "4": "Caring and Strong",
         "5": "Affectionate and Practical",
         "6": "Hard-working and Curious",
         "7": "Adventurous and Honest",
         "8": "Active and Intelligent",
         "9": "Sensitive and Sharp",
         "10": "Friendly and Helpful",
         "11": "Creative and Smart",
         "12": "Confident and Freedom loving"}
y=int(input("Enter the number corresponding to your birthday month: "))
if y==1:
   print(birthmonth["1"])
elif y==2:
   print(birthmonth["2"]) 
elif y==3:
   print(birthmonth["3"]) 
elif y==4:
   print(birthmonth["4"]) 
elif y==5:
   print(birthmonth["5"]) 
elif y==6:
   print(birthmonth["6"]) 
elif y==7:
   print(birthmonth["7"]) 
elif y==8:
   print(birthmonth["8"]) 
elif y==9:
   print(birthmonth["9"]) 
elif y==10:
   print(birthmonth["10"]) 
elif y==11:
   print(birthmonth["11"]) 
elif y==12:
   print(birthmonth["12"]) 
else: print("Enter a valid month number!") 

'''Bravo!! You have created some really cool games Way to go!!'''