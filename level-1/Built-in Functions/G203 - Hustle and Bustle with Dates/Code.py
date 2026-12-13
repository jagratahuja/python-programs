# Program ID: G203
# Exercise Type: Hustle and Bustle with Dates
# Tasks Included:
# - Task 1: Print today's date fields and estimate age from a birth month and year
# - Task 2: Check whether the current year is divisible by four
# - Task 3: Use the current month to print its number of days

# Original code starts below

''' Task 1: '''
print()
print("***** Task 1: *****")

import datetime
x = datetime.datetime.now()
print("The current date is: ",x)# datetime.datetime.now())
print("The date today is: ",x.day)
print("The current month is: ", x.month)
print("The current year is: ", x.year)

month=int(input("Enter your birth month\nFormat xx"))
year=int(input("Enter your birth year\nFormat xxxx"))
if x.month>month:
  print(x.year-year,"is the year")
  print(x.month-month,"is the month")
elif x.month<month:
  print(x.year-year-1,"is the year")
  print(x.month-month+12,"is the month")
else:
  print(x.year-year,"is the year")
  print("0 is the month")
''' Task 2: '''
print()
print("***** Task 2: *****")
x=datetime.datetime.now()
year=x.year
if year%4==0:
  print("it is a leap year")
else:
  print("It is not a leap year")

''' Task 3: '''
print()
print("***** Task 3: *****")
x=datetime.datetime.now()
month=x.month
if month in (1,3,5,7,8,10,12):
  print("IT HAS 31 DAYS")
elif month==2:
  print("IT HAS 28 DAYS")
else:
  print("IT HAS 30 DAYS")
