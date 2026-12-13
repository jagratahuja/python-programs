# Program ID: G103
# Exercise Type: To be and or not to be
# Tasks Included:
# - Task 1: Compare three triangle sides and check divisibility by 3 and 4
# - Task 2: Adjust a bill according to the membership tier
# - Task 3: Choose attractions based on the visitor's age

# Original code starts below

# You used the if elif statement to handle multiple conditions.
# What if you have 10 conditions to evaluate? Will you write 10 if..elif statements? 
# Is it possible to check for more than one condition in a single if statement or elif statement? 
# Let's check it out  



"""-----------Task 1:  All in One ---------------"""
print(" ")
print("*** Task 1: ***")
# Do you know what are isosceles and scalene triangles? 
# Here is a program to check if a triangle is equilateral, scalene or isosceles.
# Uncomment the statements and click Run 
a=input("Enter the first side of the triangle:  ")
b=input("Enter the second side of the triangle: ")
c=input("Enter the third side of the triangle: ")
if (a == b) and (a==c):
 print( "Equilateral triangle")
elif a == b and a!= c:
 print("Isosceles triangle.")
elif a == c and a!=b:
 print("Isosceles triangle.")
elif b==c and b!=a:
 print("Isosceles triangle.")
else:
 print("Scalene Triangle")
# Did you get the correct output? What do you think the program just did? 
# and operator is used in an if  statement to check if two or more conditions are true. 
# The above program,checks: 
# if side a is equal to b and side a is also equal to c. If both the conditions are true then it states that it is an equilateral triangle. (if statements)
# if  any two sides are equal to each other, but not the third, then it states it is an isosceles triangle (elif statements)
# if none of the sides are equal it is a scalene triangle (else statement)
# Uncomment the statements are click run
#a=int(input("Enter the a number:"))
#if a%3==0 or a%4==0:
#  print("The number is either divisible by 3 or by 4")
#else:
# print("Not divisible")
# What is the output you got? What do you think the program is doing?
# or operator checks if any one of  the conditions in an if statement is true. [Must Say]
# The program that you just executed, checks if the number entered by the user is either divisible by 3 or by 4.  
# The program returns true  
# If the number is divisible by 3 but not by 4
# If the number is divisible by 4 but not by 3
# if the number is divisible by 3 and by 4
num_1 = int(input("Enter a number"))
if num_1%3==0 and num_1%4==0 : 
 print("It is divisible by 3 and 4")
elif num_1%3==0  and num_1%4!=0 :
  print("It is divisible by 3")
elif num_1%3!=0 and num_1%4!=0 :
  print("It is not Divisible by 3 and 4")
else : 
  print("It is divisible by 4")
"""---------Task 2:   Its raining Discount -------------"""
print(" ")
print("*** Task 2: ***")
# Your store is giving a discount on the total purchase amount based on customer membership. 
# Write a program that calculates the discounted amount based on the below mentioned conditions:
# If membership is silver, 5% discount
# If membership is silver+ or gold, discount is 10%
# If membership is gold+ or diamond, discount is 15%
# if membership is platinum membership discount is 20%
total=int(input("Write the total amount"))
membership=int(input("Write your membership\n0 for none\n1 for Silver\n2 for Gold\n3 for Diamond\n4 for Platinum\n"))
if membership==1 :
  print(95/100*total)
elif membership==2 :
  print(9/10*total)
elif membership==3 :
  print(85/100*total)
elif membership==4 :
  print(8/10*total)
elif membership==0 :
  print(total)
else :
  print("No membership stands for this number")



"""---------Task 3:   Theme Rides -------------"""
print(" ")
print("*** Task 3: ***")
# You are managing the ticket counter at Imaginika Theme Park. Based on the age of the entrant, you issue tickets for the rides"
# Age between 5 and 7 :Toon Tango, Net Walk
# Age between 8 and 12: Wonder Splash, Termite Coaster Train
# Age greater 13: Hang Glider, Wave Rider
# If the age criteria does not match they can go for the nature walks
# Write a program that grants access to the rides based on the age conditions.
age = int(input("Enter your Age :\n"))
if age>=5 and age<=7 :
  print("You are allowed to play Toon Tango and Net Walk")
elif age>=8 and age<=12 :
  print("You are allowed to play Wonder Splash and Termite Coaster Train")
elif age>=13 :
  print("You are allowed to play Hang Glider and Wave Rider")
else :
  print("You can go for nature walks")



input()

'''You are really becoming an excellent programmer. Way to go!'''