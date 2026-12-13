# Program ID: G402
# Exercise Type: Ready for a Ride
# Tasks Included:
# - Task 1: Collect trip details and print a simulated ticket
# - Task 2: Convert centimetres to inches, feet and kilometres

# Original code starts below

# In the previous lesson, you used if-elif-else statements to create a menu based program.
# Now let us take a look at using nested if-elif statements in creating menu based programs.

''' Task 1: Booking a Ride'''
print("**** Task 1: ****")
print()
# How do you like travelling - by road or air?
# Do you know what information you need to give to the person booking your tickets?
# Some of the basic information you have to give are - date of travel, start location, destination etc.
# Let's write a “Booking a Ride” program that takes these basic information to book tickets. 

print('Welcome to the ticket counter. ')
Start_Place = input("Where do you want the trip to start?")
End_Place = input("Where would you like to go to? ")
People_Num = int(input('How many people do you want to have tickets for? '))
Travel_Date = input('What date would you like to travel? ')
print('Ok. So your ticket has a starting destination of', Start_Place, "and it ends up in", End_Place, ". It is a trip for", People_Num, "and it is set for the", Travel_Date)

''' Task 2: Metric Convertor'''
print("**** Task 2:  ****")
print()
# Write a Metric Conversion program that converts from one metric to another metric.
# You can start with:
# 1. cm to inch (Hint: divide the cm value by 2.54)
# 2. inch to feet (Hint: divide the inch value by 12)
# 3. meter to kilometer (Hint: divide the meter value by 1000)
# You can add more to the list.

print('I am a Metric Conversioner. ')

value = int(input('What number as centimeters do you want me to convert?'))
inch = value / 2.54
feet = inch / 12
km = value / 100000
print(value, 'centimeters is equal to', inch, 'inches')
print(inch, 'inch is equal to', feet, 'feet')
print(value, 'centimeters is equal to', km, 'kilometers')

'''Brilliant!! You have successfully used nested if statements to create menu based programs. Now you are all set to take any challenge!! Kudos!'''