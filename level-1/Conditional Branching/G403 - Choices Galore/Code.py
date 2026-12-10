# Program ID: G403
# Exercise Type: Choices Galore
# Tasks Included:
# - Task 1: Choose and price a bicycle accessory
# - Task 2: Pick a book collection from the available categories
# - Task 3: Match survey answers to a personality description

# Original code starts below

# When was the last you visited a sports shop? How did you go about selecting the sports equipment you wanted?
# Just the way you like to go to specific choices, we can create programs that help you do the same.
# Lets try!

''' Task 1: Cycle Accessories Store'''
print("**** Task 1:  ****")
print()
# You visited a Cycle Accessories store recently and decided to help the store manager by creating a program that will help customers make their purchases online.
# The store sells the following products:
# Cycle Locks  - 1. Lock with Key (INR 199) 2.Combination Lock (INR 499)
# Cycle Pumps  - 1. Foot Pump (INR 1099)    2. Hand Pump (INR 599)
# Cycle Lights - 1. USB Powered (INR 1499)  2. Battery Powered (INR 299)
# Cycle Bottle Holder - 1. Side Access Holder (INR 499) 2.Bike Bottle Cage (INR 399)

cycle = int(input('What would you like to buy\n1 for Cycle Locks\n2 for Cycle Pumps\n3 for Cycle Lights\n4 for Cycle Bottle Holders '))
if cycle == 1:
  lock = int(input('Which one do you want\n1 for Key\n2 for Combination Lock'))
  if lock == 1:
    print('It will cost 199 rupees. ')
  elif lock == 2:
    print('It will cost 499 rupees. ')
  else:
    print('That is an invalid answer')
elif cycle == 2:
  pump = int(input('Which one do you want\n1 for Foot Pump\n2 for Hand Pump'))
  if pump == 1:
    print('It will cost 1099 rupees. ')
  elif pump == 2:
    print('It will cost 1499 rupees. ')
  else:
    print('That is an invalid answer')
elif cycle == 3:
  light = int(input('Which one do you want\n1 for USB Powered\n2 for Battery Powered'))
  if light == 1:
    print('It will cost 1499 rupees. ')
  elif light == 2:
    print('It will cost 299 rupees. ')
  else:
    print('That is an invalid answer')
elif cycle == 4:
  bot_holder = int(input('Which one do you want?\n1 for Side Access Holder\n2 for Bike Bottle Cage'))
  if bot_holder == 1:
    print('It will cost 499 rupees. ')
  elif bot_holder == 2:
    print('It will cost 399 rupees. ')
  else:
    print('That is an invalid answer')
else:
  print('That is an invalid answer')

''' Task 2: Box of Books'''
print("**** Task 2:  ****")
print()
# Write a program for a book store that provides "Box of Books" based on either the Author selection or Series selection.
# Here are the option under Authors and Series selection:
# Featured Authors:
#   1. Ruskin Bond (The customer get the following books for INR 450: 1.Great Short Stories for children 2.Stories of Wisdom 3.The room of many colours
#   2. J.K.Rowling (The customer get the following books for INR 650: 1.Quidditch Through The Ages 2.Tales of Beedle the Bard 3.Fantastic Beasts)
# Featured Series
#    1. Diary of Wimpy Kid (12 books for INR 2530)
#    2. Geronimo Stilton (10 books for INR 2025)
#    3. Amar Chithra Katha (10 books for INR 900)

option = int(input('Do you want a series (1) or an author colection (2) ? '))
if option == 1:
  series = int(input('What series would you like? \n1 for Diary of a Wimpy Kid \n2 for Geronimo Stilton\n 3 for Amar Chithra Katha'))
  if series == 1:
    print('Ok! It has 12 books for 2530 rupees')
  elif series == 2:
    print('Ok! It has 10 books for 2025 rupees')
  elif series == 3:
    print('Ok! It has 10 books for 900 rupees')
  else:
    print('This number does not stand for any series ')
elif option == 2:
  author = int(input('What author colection book would you like? \n1 for Ruskin Bond \n2 for JK Rowling'))
  if author == 1:
    print('Ok! It has Great Short Stories For Children, Stories Of Wisdom, and The room of many color for 450 rupees')
  elif author == 2:
    print('Ok! It has Quidditch Through The Ages, Tales Of Beedle The Bard, and Fantastic Beasts And Where To Find Them for 650 rupees')
  else:
    print('This no. does not stand for any author ')
else:
  print('That is invalid')


''' Task 3: What is your personality'''
print("**** Task 3:  ****")
print()
# Do you know one can find out more about a person by getting to know details of 
#  - the food they like to eat, 
#  - the time of the day they enjoy etc.
# Ready to create a program that can predict a person’s personality by asking some simple question
# Here some sample questions you can ask and choices you can provide
# - What is your favourite food - Salad or Burger
# - What is your favourite part of the day - Morning and Evening
# - What would you do if you won a lottery - Spend or Save
# Now based on the combination of choices, you can make a prediction of their personality.Here is are some predictions:
# If Food=Salad, Part of the day = Morning and Use of lottery = Spend then display "You are a person who likes to live life to the fullest"
# If Food=Salad ,Part of the day = Evening and Use of lottery = Spend then display "You are a person who believes every day is a good day"
# If Food=Salad , Part of the day = Evening and Use of lottery = Save then display "You are a person who believes in planning"
# If Food=Burger ; Part of the day = Evening and Use of lottery = Save then display "You are person who looks forward to things with a plan in hand"
# If Food=Burger ; Part of the day = Morning and Use of lottery = Spend then display "You are person who believes in fast pace of life"
# If Food=Burger ; Part of the day = Morning and Use of lottery = Save then display "You believe in a simple life"
# If Food=Burger ; Part of the day = Evening and Use of lottery = spend then display "You are a person who is organized and fast with work"
# If Food=Salad ; Part of the day = Morning and Use of lottery = Save then display "You beieve in a bright future"
# Use questions and combinations given above, to write a program that accepts the choice from the user and displays their personality. You can change or add more

food = int(input('What is your favorie food\n1 for salad\n2 for burger? '))
part = int(input('What is your favorite part of the day?\n1 for Morning\n2 for Evening? '))
lottery = int(input('What would you do with lottery money?\n1 for spend\n2 for save '))
if food == 1:
  if part == 1:
    if lottery == 1:
      print("You are a person who likes to live life to the fullest")
    elif lottery == 2:
      print("You beieve in a bright future")
  elif part == 2:
    if lottery == 1:
      print("You are a person who likes to live life to the fullest")
    elif lottery == 2:
      print("You are a person who believes in planning")
elif food == 2:
  if part == 1:
    if lottery == 1:
      print("You are person who believes in fast pace of life")
    elif lottery == 2:
      print("You believe in a simple life")
  elif part == 2:
    if lottery == 1:
      print("You are a person who is organized and fast with work")
    elif lottery == 2:
      print("You are person who looks forward to things with a plan in hand")





'''Awesome job!! You have created a mini Amazon store. Way to go!!'''