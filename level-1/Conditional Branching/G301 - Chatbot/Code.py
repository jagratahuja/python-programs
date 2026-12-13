# Program ID: G301
# Exercise Type: Chatbot
# Tasks Included:
# - Task 1: Respond to a number in a guessing activity
# - Task 2: Work through an area calculator conversation
# - Task 3: Select a bouquet and display its cost
# - Task 4: Simulate customer support by phone or email

# Original code starts below


# Have you heard of chatbot? 
# Chatbot is a computer program that chats like a real person. For example Swelly is a Facebook Messenger chatbot.
# Take a look at this video, that shows what a conversational banking chatbot looks like:(copy and paste the below link on a new tab/window)
# https://www.youtube.com/watch?v=SNQGypLBJys
# Are you ready to chat with your computer?

'''------- Task 1: Number Maestro'''
print("*** Task 1: ****")
print()
# Write a program that introduces you as “Number Maestro” and accept a number between 1 to 100 from the user.
# If the number is lesser than 1 or greater than 100, print an error message
# If the number is 50, print that the number is 50
# If the number is 100, print that the number is 100
# if the number is between 1 and 50, print that the number is between 1 and 50
# If the number is between 50 and 100, print that the number is between 50 and 100

num = int(input('I am the Number Maestro! Enter a number from 1 to 100.'))
if num == 50:
  print('The number is 50. ')
elif num == 100:
  print('The number is 100. ')
elif num > 1 and num < 50:
  print('The number is less than 50 but more than 1. ')
elif num > 50 and num < 100:
  print('The number is less than 100 but more than 50. ')
else:
  print('This number is not in the range of 1 and 100. ')


'''------- Task 2: Area Calculator Genie'''
print("*** Task 2: ****")
print()
# Have you heard of the Aladdin story? What did the genie do in that story?
# Helps Aladdin with all his work.
# Ready for a challenge! Write a program that acts like a genie to check if the user knows about geometrical shapes
# If yes, it should calculate the area of either a 
# Square (Area = Side * Side)
# Rectangle (Area = Length * Breadth)
# Circle (Area = 3.14 * radius * radius)

print('Hello! I am the Geometrical Shapes Genie.')
yes_no = int(input('Do you know about geometirc shapes,\n1 for Yes\n2 for No? '))
if yes_no == 1 :
  shape = int(input("Great! Do you want me to calculate the area of a square (0), rectangle (1), or circle(2)?")) 
  if shape == 0 :
    side1 = int(input('Write the length of one of the sides: '))
    print('The area of your square is: ', side1*side1)
  elif shape == 1 :
    side1 = int(input('Write the length: '))
    side2 = int(input('Write the Breadth: '))
    print('The area of your rectangle is: ', side1*side2)
  elif shape == 2 :
    side1 = int(input("Write a radius': "))
    print('The area of your cirle is: ', 3.14 * side1 * side1)
  else :
    print("This no. does not stand for any shape, try again")
elif yes_no == 2 :
  print("Oh I am sorry. I can not help you then. ")
else:
  print("That is not a valid answer.")




'''------- Task 3: Flowers on a Click'''
print("*** Task 3: ****")
print()
# You have to write a program that asks a customer if they like bouquets 
# If yes, ask them to  select a flower bouquet of their choice. You can use the following to start with:
#  - Rose and Lily 
#  - Orchid and Tuberose
#  - Rose and Carnation 
#  - Carnation and Orchids 
# Once the customer specifies their choice, you need to:
#  - Tell them the cost
#  - Get their address
# And send a message that it will be delivered to that address and they can pay by card, cash or Google Pay
# If the customer does not like bouquets choice, tell them to visit the website

bouquets = int(input('Do you want a flower bouquet?\n 1 for Yes\n2 for No '))
rl = 75
ot = 120
rc = 150
co = 145
if bouquets == 1:
  userBouquetChoice = int(input('Which flower bouquet would you like? Rose and Lily(1), Orchid and Tuberose (2), Rose and Carnation(3), or Carnation and Orchids (4) '))
  if userBouquetChoice == 1 :
    print('The price of the bouquet is', rl)
    ad = input('What is the address we should send it to? ')
    print("Ok")
  elif userBouquetChoice == 2 :
    print('The price of the bouquet is', ot)
    ad = input('What is the address we should send it to? ')
    print("Ok")
  elif userBouquetChoice == 3 :
    print('The price of the bouquet is', rc)
    ad = input('What is the address we should send it to? ')
    print("Ok")
  elif userBouquetChoice == 4 :
    print('The price of the bouquet is', co)
    ad = input('What is the address we should send it to? ')
  else:
    print('Thats invalid')
elif bouquets == 2 :
  print('Vist the website. ')

'''------- Task 4: At Your Service'''
print("*** Task 4: ****")
print()
# You are in charge of the customer support centre in a software company.
# Can you write a program that:
# - Welcomes the customers and accept their query.
# - Checks with the customer on how they would like to resolve their query ( via phone/email)
# - Accepts the choice accordingly and display a suitable message.

print('Hello! Welcome to Costumer Servce. ')
query = input('What is your problem? ')
Way = int(input('Do you want to solve your query via phone(1) or email?(2) '))
if Way == 1 :
  phone_num = input("What is your phone number? ")
  print('Ok! We will call you now. Thank you for coming to Customer Service!')
elif Way == 2 :
  email = input("What is your email? ")
  print('Ok! One of our members are emailing you now. Thank you for coming to Customer Service!')
else:
  print('Hmmm... I am not sure what that means. ')

input()


'''Great! You really have the knack for decision making.'''