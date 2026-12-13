# Program ID: G401
# Exercise Type: Lets get Calculating
# Tasks Included:
# - Task 1: Find a perimeter for the selected shape
# - Task 2: Translate a fixed greeting into a selected language
# - Task 3: Look up the capital of a selected country

# Original code starts below

# What do you do when you have to place an order in a restaurant? 
# Just the way you get options to choose from a menu card, in the same way you can write programs that give options for a user to choose from.
# Let's take a look.
'''Task 1: Perimeter Calculator'''
print()
print("****Task 1: *****")
# Given below is a menu based Perimeter calculator.
# The calculator calculates the perimeter of:
# -  rectangle [Formula: 2*(length+width)]
# -  square [Formula: 4*length of side]
# -  circe[Formula: 2*(3.14*radius)]
# -  triangle [Formula: length + base + side]
# The menu has been created for you.
# Uncomment the statements and for each of the if statements write the relevant code.
print("***** Perimeter Calculator *****")
print("Select the shape for which the perimeter needs to be calculated")
print("1. Rectangle")
print("2. Square")
print("3. Circle")
print("4. Triangle")
choice=int(input("Enter your choice: "))
if choice==1:
  LENGTH= float(input("Enter the Length"))
  Width=float(input("Enter the Width"))
  print(2*(LENGTH+Width))
elif choice==2:
  length=float(input("Enter the length"))
  print(4*length)
elif choice==3:
  radii=float(input("Enter the radius"))
  print(2*(3.14*radii))
elif choice==4:
  lengTh = float(input("Enter the length"))
  base=float(input("Enter the base"))
  side=float(input("Enter the side"))
  print(lengTh+base+side)
else:
  print("This no. does not stand for any shape")
'''Task 2: Good Morning'''
print()
print("****Task 2: *****")
# How do you wish a person when you get up in the morning? 
# Want to try writing a program that can wish a person “Good Morning” in a language other than english?
# Go ahead and write a program where one can select the language to wish Good morning. You can start with these options:
# English - Good Morning!
# Italian - Buongiorno!
# Spanish - Buenos Dias!
# German - Guten morgen!
# French - Bonjour
# Quit
print("Hi, I am the transaltor.\nToday I will translate Good Morning into the language you will say.")
language=int(input("Which language do you wanna translate??\n1 for Italian\n2 for Spanish\n3 for German\n4 for French"))
if language==1 :
  print("Boungiorno")
elif language==2 :
  print("Buenos Dias")
elif language==3 :
  print("Guten morgen")
elif language==4 :
  print("Bonjour")
else :
  print("This no. does not stand for any language.")
'''Task 3: Country and Capital'''
print()
print("****Task 3: *****")
# Have you visited different states/countries? Can you name some? 
# Of the different states and countries you have visited, can you tell me their capital?
# Let's write a menu driven program that gives the capital of the country/state selected.
# You can start with the list below:
# 1. Bhutan - Thimphu
# 2. Canada - Ottawa
# 3. France - Paris
# 4. Germany - Berlin
# 5. India - New Delhi
# 6. Malaysia - Kuala Lumpur
# 7. Nepal - Kathmandu
# 8. South Korea - Seoul
# 9. Sweden - Stockholm
# 10. Poland - Warsaw
print("Hi, I am your Social Science Book ChatBot and I remember all the capitals printed in me")
country=int(input("Which country's capital do you want to know?\nBhutan(1)\nCanada(2)\nFrance(3)\nGermany(4)\nIndia(5)\nMalaysia(6)\nNepal(7)\nSouth Korea(8)\nSweden(9)\nPoland(10)\n"))
if country==1 : print("Thimpu")
elif country==2 : print("Ottawa")
elif country==3 : print("Paris")
elif country==4 : print("Berlin")
elif country==5 : print("New Delhi")
elif country==6 : print("Kuala Lumpur")
elif country==7 : print("Kathmandu")
elif country==8 : print("Seoul")
elif country==9 : print("Stockholm")
elif country==10 : print("Warsaw")
else : print("This number does not stand for any country.")
  
  
  
  
input()
'''Great! You are really getting the hang of writing menu based programs. Way to go!!'''