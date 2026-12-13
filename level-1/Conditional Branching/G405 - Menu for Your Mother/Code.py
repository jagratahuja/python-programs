# Program ID: G405
# Exercise Type: Menu for Your Mother
# Tasks Included:
# - Task 1: Suggest or accept meals and print a menu for the next day

# Original code starts below

# You all must enjoy what your mother cooks. 
# Let's build a program that will help your mother decide what to cook for breakfast, lunch and dinner.
# Ready to start.
''' Task 1: Whats Cooking'''
# Write a menu based  program for your mother, which will help her decide what needs to be cooked for breakfast, lunch and dinner.
# Once the decision is made, an announcement for the same should be displayed on the screen

print('Hi Mommy! I am gonna help you make a menu! ')
breakfast = input('What are you thinking to make for breakfast tomorrow? ')
if breakfast == 'noodles':
  print('Yes, I was thinking of that too!')
else:
  print('Hmm.. Thats a good idea but I was thinking of noodles ')
  choice = int(input('Do you want to take my idea (1) or yours (2)?'))
  if choice == 1:
    print('Yay!')
    breakfast = 'noodles'
  elif choice == 2:
    print('Ok!')
lunch = input('What are you thinking to make for lunch tomorrow? ')
if lunch == 'paneer parantha':
  print('Yes I was thinking of that too!')
else:
  print('Hmm.. Thats a good idea but I was thinking of paneer parantha. ')
  choice = int(input('Do you want to take my idea (1) or yours (2)?'))
  if choice == 1:
    print('Yay!')
    lunch = 'paneer parantha'
  elif choice == 2:
    print('Ok!')
dinner = input('What are you thinking to make for dinner tomorrow? ')
if dinner != 'pizza':
  print('Ok, But I think Pizza would be good')
  choice = int(input('Do you want mine (1) or yours (2)?'))
  if choice == 1:
    print('Yay!')
    dinner = 'pizza'
  elif choice == 2:
    print('Ok!')

print('Ok. Here is the final menu')
print("Tomorrow's Menu")
print('Breakfast: ',breakfast)
print('Lunch: ',lunch)
print('Dinner: ',dinner)
print('Midnight Snacks: Chips and Fruits')