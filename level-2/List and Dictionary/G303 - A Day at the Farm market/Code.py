# Program ID: G303
# Exercise Type: A Day at the Farm market
# Tasks Included:
# - Task 1: Set up inventory quantities
# - Task 2: Define unit prices
# - Task 3: Collect quantities for a shopping list
# - Task 4: Calculate the total bill from quantities and prices

# Original code starts below

# Mr.Beaver and Mr.Bumblebee have opened a farm market.
# They need your help for the following tasks:
# Task 1: Create inventory stock of items
# Task 2: Create the price list for the items
# Task 3: Get the shopping list
# Task 4:Create a function that generates the bill. The bill should take into consideration
# - Checking the inventory stock 
# - Checking the price list

'''Task 1: Create Inventory Stock'''
print("****** Task 1: ******")
print()
# Create a dictionary with items and their stock.
# You can start with the following items:
# Banana - 10
# Apple - 15
# Orange - 32
# Pear - 15
# Print the stock after creating the dictionary
stock={"Banana":10,"Apple":15,"Orange":32,"Pear":15}
print(stock)
'''Task 2: Create the price list'''
print("***** Task 2: *****")
print()
# Create a dictionary that stores the price for the items.
# Here is the price for the items:
# Banana - 20
# Apple - 80
# Orange - 60
# Pear - 90
price={"Banana":20,"Apple":80,"Orange":60,"Pear":15}
'''Task 3: Getting the Shopping List'''
print("***** Task 3: *****")
print()
# Write the code to get the quantity of each item from the user.
# If the user does not want a particular item, they need to enter 0.
# Hint: Create a copy of the item list and get the user to enter the quantity for each item.
quantity={}
for i in price:
  print("How many",i,"do you want")
  items=int(input())
  quantity[i]=items
print (quantity)

'''Task 4: Compute the Bill'''
print("***** Task 4: *****")
print()
# Create a function to calculate the total price for items ordered.
# The function must:
# - Check the stock of items
# - Display the total price
tot=0
for i in stock:
  if stock[i]<quantity[i]:
    print("Sorry, The order can't be placed due to high quantity demand for",i)
  else:
    tot=tot+(quantity[i]*price[i])
    print("Order Placed for",i)
print("You need to pay",tot,"rupees to me")
#oh kk









'''Brilliant!! You have automated the inventory related tasks.. Awesome!!'''