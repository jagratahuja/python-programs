# Program ID: G303
# Exercise Type: Pizza Stop
# Tasks Included:
# - Task 1: Select a pizza and crust, look up the price and simulate delivery details

# Original code starts below

# Which is your favourite pizza joint?
# Have you gotten pizza ordered online?  
# Did you know that your orders on domino are taken by a chatbot?
# Take a look at this video to know more-
# https://www.youtube.com/watch?v=lmKqmPoU2ec
# Ready to create a program that takes order online
# Let's get started.
'''Task: Pizza Time'''
print()
print("*** Task 1: ***")
print()
# You have opened a mini pizza joint in your neighbourhood.
# You want to create a program to take the orders so that, one can use their device to place orders
# The options you provide are :
# - Type of pizza -Veg / Non-veg
# - Veg Options - Farm House, Deluxe Veggie
# - Non-Veg Options - Chicken supreme, Chicken sausage
# - Type of crust - Thin/ Pan
# - The rate card is as follows:
# Farm House Thin crust- INR 250
# Deluxe Veggie Thin crust -INR 300
# Farm House Pan Crust - INR 300
# Deluxe Veggie Pan Crust - INR 350
# Chicken supreme Thin crust - INR 400
# Chicken sausage Thin crust - INR 450
# Chicken supreme Pan Crust - INR 450
# Chicken sausage Pan Crust - INR 475
# Remember to take the address and phone number of the customer and let them know the order will be delivered in 30 minutes.
type_pizza = int(input("Which pizza do you want\nVeg(1)\nNon-Veg(2)"))
if type_pizza==1 :
  crust = int(input("Which crust do you want\n1 for Thin\n2 for Pan"))
  pizza=int(input("Which type of pizza do you want?\n1 for Farm House\n2 for Deluxe Veggie\n"))
  if pizza==1 and crust==1 :
    print("You need to pay 250")
  elif pizza==1 and crust==2 :
    print("You need to pay 300")
  elif pizza==2 and crust==1 :  
    print("You need to pay 300")
  elif pizza==2 and crust==2 :
    print("You need to pay 350")
  else :
    print("Please enter a valid no.")
  address=input("Please enter your address")
  PHONE=input("Please enter your phone no.")
  if address=="" or PHONE=="" :
   print("Please enter a valid address/Phone no.")
  else :
    print("Ok, The order will be delivered to you in 30 minutes.")
elif type_pizza==2 :
  crust = int(input("Which crust do you want\n1 for Thin\n2 for Pan"))
  if crust==1 or crust==2 :
   pizza=int(input("Which type of pizza do you want?\n1 for Chicken Supreme\n2 for Chicken Sausage\n"))
   if pizza==1 and crust==1 :
     print("You need to pay 400")
   elif pizza==1 and crust==2 :
     print("You need to pay 450")
   elif pizza==2 and crust==1 :  
     print("You need to pay 450")
   elif pizza==2 and crust==2 :
     print("You need to pay 475")
   else :
     print("This no. does not stand for any pizza")
   address=input("Please enter your address")
   PHONE=input("Please enter your phone no.")
   if address=="" or PHONE=="" :
     print("Please enter a valid address/Phone no.")
   else :
     print("Ok, The order will be delivered to you in 30 minutes.")
  else :
    print("Enter a valid no.")
    
    
    
input()