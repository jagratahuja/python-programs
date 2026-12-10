# Program ID: G101
# Exercise Type: Array of Data
# Tasks Included:
# - Task 1: Shuffle fruit names and print them by index
# - Task 2: Group grocery items in lists
# - Task 3: Append, delete and count entries in a list of space objects
# - Task 4: Update the grocery lists

# Original code starts below

# The Beaver family has recently moved into your neighbourhood. 
# They are busy settling and have requested your help.
# Are you ready to help them?

'''Task 1: Tutti Frutti'''
print("******Task 1: ******")
print()
# Mr.Beaver wants you to help them in buying groceriesYou decide to write a program using the Python list, to speeden up the process.
# So, in layman terms, what is a list? 
# A list is a number of items or names written or grouped together. For example:
# A list of fruits would be: Banana, Kiwi, Apple, Grapes
# In Python, to create the same list of fruits, we put the fruits within a square bracket and then assign it to a variable. For example:
# For example:
import random
fruits = ["Banana", "Kiwi", "Apple", "Grapes"]
random.shuffle(fruits)
#print(fruits[-3])
for i in range(len(fruits)):
  print(fruits[i])
# Here the variable fruits stores the list of fruits, each separated by a comma.
# If you want to access any of the items in  the list you will need to use something called the index, which is the position of the item in the list. 
# Note that the position of the item starts with 0
# To display the item from the list you can use the print() as given below:
# print(fruits[0])
# Here you need to specify the index number  of the item you want in the square bracket after the variable name.
# Uncomment the statements below and click Run to display the list of fruits.
#fruits = ["Banana", "Kiwi", "Apple", "Grapes"]
#print(fruits[0])
#print(fruits[1])
#print(fruits[2])
#print(fruits[3])
# What did you observe? 
# Can you change the code to print the list of fruits using a for loop?
'''Task 2:  Grocery Dam'''
# Mr.Beaver wants you to get the following items from the Supermarket:
# Bakery Items: Bread, Bagels, Muffins, Cookies, Croissant
# Vegetables: Lettuce, Spinach, Carrots, Corn, Tomato, Ladyfinger
# Can you create a separate Python list for the bakery items and vegetables, and display the output?
Bakery=["Bread","Bagels","Muffins","Cookies","Croissant","Cheese"]
Vegetables=["Lettuce","Spinach","Carrots","Corn","Tomato","Ladyfinger"]
print(Bakery,"\n",Vegetables)

''' Task 3: Append or Not '''
print("***** Task 3: *****")
print()
# Uncomment the statement and click Run.
spaceobj=["rocket","planet","asteroid"]
print(spaceobj)
# What did you observe? 
# print(spaceobj) will display all the items on one line.
# Have you wondered if you can add, delete or replace items in a list?
# Let's check it out.
# Uncomment the statements, click Run and observe the output
#print("***Replacing an item in a list***")
spaceobj=["rocket","planet","asteroid",]
#spaceobj[1]="alien"
print(spaceobj)
#print()
#print("***Adding an item to the end of the list***")
spaceobj.append("moon")
print(spaceobj)
#print()
#print("***Deleting an item to the list***")
del spaceobj[1]
print(spaceobj)
#print(“***Count of particular item in a list***”)
print(spaceobj.count("rocket"))
print(spaceobj.count("alien"))

# Did you notice any change to the items in the list?
# Here spaceobj[1]="alien" replaces the second item in the list i.e. “planet” with “alien” 
# In spaceobj.append("moon") the function append() adds an item to the end of the list. Here the item "moon" is added to the end of the list
# In del spaceobj[1] the function del() deletes an item and reshuffles the index. Here the item in the position [1] which is deleted. In the example, "alien" is deleted from the list.
# In spaceobj.count("rocket"), the function count() counts the occurrence of the item specified. Here it counts how many times the item rocket is present in the list.
# Note: spaceobj.insert(2,”rock”) will insert "rock" in the index position 2

'''Task 4: More to append'''
print("***** Task 4: ******")
print()
# Mr.Beaver realized that he had forgotten to add cabbage and potato to the vegetable list. He also wants you to remove “Bagel”  from the bakery list.
# Can you help him with it?
Vegetables.append("cabbage")
Vegetables.append("Potato")
del Vegetables[1]
del Bakery[1]
print(Vegetables)
print(Bakery)
'''Fantastic!! You have made a great start with lists.'''