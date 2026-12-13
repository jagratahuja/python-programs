# Program ID: G104
# Exercise Type: Pythagoras Theorem Calculator
# Tasks Included:
# - Task 1: Calculate the hypotenuse or find a missing leg from two known sides

# Original code starts below

# Do you know what the Pythagoras Theorem is? 
# The Pythagoras theorem states that “In a right-angled triangle,  the square of the hypotenuse side is equal to the sum of squares of the other two sides“. 
# The sides of this triangle have been named as Perpendicular, Base and Hypotenuse.
# The hypotenuse is the longest side, as it is opposite to the angle 90°.

"""-------Task 1:  What's missing in the right angled triangle? ------"""
print(" ")
print("*** Task 1: ***")

# Write a program to calculate the hypotenuse or one of the sides of the right angled triangle.
Pythagoras = int(input("What side do you want to find\n1 for Hypotenuse\n2 for other sides\n"))
if Pythagoras==1 :
  base=float(input("Enter the value of base"))
  perpendicular = float(input("Enter the value of perpendicular"))
  print("Hypotenuse = ",(base**2 + perpendicular**2)**0.5)
elif Pythagoras==2 :
  b=float(input("Enter the other side"))
  h = float(input("Enter the hypotenuse side"))
  if h>b :
    print("Other side = ",(h**2-b**2)**0.5)
  else :
    print("You have entered the wrong value, Please try again")
else :
  print("This number does not stand for any side, Please try again")

input()
''' Awesome!! You have successfully created a Pythagorean Theorem calculator. Congratulations!!'''
