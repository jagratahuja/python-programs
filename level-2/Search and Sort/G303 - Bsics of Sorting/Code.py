# Program ID: G303
# Exercise Type: Bsics of Sorting
# Tasks Included:
# - Task 1: Review the purpose of sorting
# - Task 2: Exchange two values using a temporary variable
# - Task 3: Exchange two numbers using addition and subtraction

# Original code starts below

# In this node we will swap two numbers that the user enters

'''''''''''Task 1: What is sorting?'''''''''''''''
# Sorting is the process of arranging numbers in an ascending or descending order.

# For example= [6,7,2,3,1]
# After sorting= [1,2,3,6,7]
''''''''''''''''''''''''''''''''''''''''''

'''''''Task 2: Using a third variable! '''''''''''''''
# Get two numbers as user input n1,n2
# first one has been done for you
n1=input("enter a number")
# try writing code for n2
n2=input("Pleae enter anothr number")
# Swap them using a third variable n3
n3=n1
n1=n2
n2=n3
print(n1,n2)
''''''''''''''''''''''''''''''''''''''''''

'''''''''''Task 3 '''''''''''''''
# Now let's make it little harder.
# Can you swap two variables without a third variable?
# Trick is simple, involves a little bit of maths.
n3=int(input("Enter a number for n3. "))
n4=int(input("Enter an number for n4. "))
# Write your code here
n3=n3+n4
n4=n3-n4
n3=n3-n4
print(n3,n4)
print("After swapping n3="+str(n3))
print("After swapping n4="+str(n4))
''''''''''''''''''''''''''''''''''''''''''
