# Program ID: Question 13
# Exercise Type: Days in a Month
# Tasks Included:
# - Task 1: Group month numbers by their possible day counts

# Original code starts below

month=int(input("Enter month number (1-12): "))
if month==1 or month==3 or month==5 or month==7 or month==8 or month==10 or month==12:
    print("31 days")
elif month==4 or month==6 or month==9 or month==11:
    print("30 days")
elif month==2:
    print("28 or 29 days")
else:
    print("Invalid month number")
