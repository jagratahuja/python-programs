# Program ID: G101
# Exercise Type: An(tu)ple
# Tasks Included:
# - Task 1: Create and iterate through a tuple
# - Task 2: Select a random code
# - Task 3: Retrieve a tuple element by index
# - Task 4: Plan how to add codes using a tuple and its length
# - Task 5: Count and check for a code in the tuple

# Original code starts below

# Mr.Ante works with data that needs to be kept secure.
# He is juggling many tasks and has requested your help.
# Ready to help him?

''' Task 1:  All about tuples '''
print("***** Task 1: *****")
print()
# Mr.Ante has a list of code that needs to be secured. 
# He decides to write a program using the Python tuple.
# So, in simple terms, what is a tuple? 
# A tuple is a collection which is ordered and unchangeable.
# In Python, data in a tuple is written within round brackets and assigned to a variable. 
# For example:
mytuple = ("red", "blue", "green")
print(mytuple)
#not appended list
# To access tuple items, you specify the  positional index number, inside square brackets.
# Uncomment the statements below and click run to print the items in the tuple.
import random
#mytuple = ("red", "blue", "green")
for i in range(3):
 print("Element ",i," is",mytuple[i])

''' Task 2:   Code assignment '''
print("***** Task 2: *****")
print()
# Mr.Ante has unique code consisting of numbers and words.
# He assigns this code to new employees who join his organization.
# Here is the list of the codes: 
mytuple=("ap089", "ba42n", "ch67ry", "78ange", "ki612", "mel303", "458go")
# He wants you to write a program to:
# - Store the code in a tuple
# - Get the name of the new employee as input
# - Randomly assign a code from the tuple to the new employee [Hint: Use the random.choice() function]
name=input("Enter a name fast")
code=random.choice(mytuple)

''' Task 3: Code (Dis)organized '''
print("***** Task 3: *****")
print()
# Mr.Ante wants to change the code "mel303" to "ben405". 
# He has written the code and wants to check if it works. 
# Uncomment the statements and observe the result.

#mytuple[5]="ben405"
print(mytuple[5])

# What did you observe?
# You cannot change its values. Tuples are unchangeable.
# Comment the above statements back
# Mr. Ante wants you to think of a workaround of changing the above code.
# Can you help him? 
# Here is a workaround. Uncomment the statement below and click Run.

#y = list(mytuple)
#y[5] = "ben405"
#mytuple = tuple(y)
#print(mytuple)

# Here we use the swapping technique. 
# - First convert the tuple into a list
# - Make change to the value in the list
# - Convert the list back into a tuple

''' Task 4: Codify '''
print("***** Task 4: *****")
print()
# Mr.Ante has been given 5 additional code to add.
# Here are the codes:
# "we342","kl782","pr907","sh149"
# Before adding the code: 
# - Check the number of items in the tuple.
# - If the number of items is less than 10, add the codes
# - If the number of items is more than 10, create a new tuple to add the items. 
# Hint 1: Use len() function to find the number of items. For ex:len(mytuple)
# Hint 2: Use swapping technique (shown in previous task) to add items

''' Task 5: Present or absent '''
print("***** Task 5: *****")
print()
# Uncomment the statements below and click Run

x = mytuple.count("pr907")
print(x)

# What did you observe? 
# count() function returns the number of occurrences of a search string.
# Mr.Ante wants you to write a program that
#  - Takes the input code from the user
#  - Checks if it is already present in the tuple
#  - Displays a message “Already available, if present
user=input("Enter a unique code you want to check")
if user in mytuple:
  print("It is there")










'''Fantastic!! You have made a great start with tuples.'''
