# Program ID: Question 14
# Exercise Type: Leap Year
# Tasks Included:
# - Task 1: Check the leap year rules with nested conditions

# Original code starts below

year=int(input("Enter a year: "))
if year%4==0:
    if year%100==0:
        if year%400==0:
            print("Leap year")
        else:
            print("Not a leap year")
    else:
        print("Leap year")
else:
    print("Not a leap year")
