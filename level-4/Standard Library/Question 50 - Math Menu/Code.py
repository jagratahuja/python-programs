# Program ID: Question 50
# Exercise Type: Math Menu
# Tasks Included:
# - Task 1: Display the ten menu options and read a choice on each iteration
# - Task 2: Read any required operands and display the selected result
# - Task 3: Handle choices outside the menu

# Original code starts below

import math

print("1. Square Root")
print("2. Power")
print("3. Factorial")
print("4. Sine")
print("5. Cosine")
print("6. Tangent")
print("7. Floor Value")
print("8. Ceil Value")
print("9. Log (base 10)")
print("10. Value of Pi")

for i in range(10):
    ch=int(input("Enter your choice: "))

    if ch==1:
        x=float(input("Enter number: "))
        print("Square root:",math.sqrt(x))

    elif ch==2:
        a=float(input("Enter base: "))
        b=float(input("Enter power: "))
        print("Result:",math.pow(a,b))

    elif ch==3:
        x=int(input("Enter number: "))
        print("Factorial:",math.factorial(x))

    elif ch==4:
        x=float(input("Enter angle in radians: "))
        print("Sine:",math.sin(x))

    elif ch==5:
        x=float(input("Enter angle in radians: "))
        print("Cosine:",math.cos(x))

    elif ch==6:
        x=float(input("Enter angle in radians: "))
        print("Tangent:",math.tan(x))

    elif ch==7:
        x=float(input("Enter number: "))
        print("Floor value:",math.floor(x))

    elif ch==8:
        x=float(input("Enter number: "))
        print("Ceil value:",math.ceil(x))

    elif ch==9:
        x=float(input("Enter number: "))
        print("Log base 10:",math.log10(x))

    elif ch==10:
        print("Value of Pi:",math.pi)

    else:
        print("Invalid choice")
