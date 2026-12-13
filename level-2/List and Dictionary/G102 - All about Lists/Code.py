# Program ID: G102
# Exercise Type: All about Lists
# Tasks Included:
# - Task 1: Check a guessed codeword against a list
# - Task 2: Record hours and assign points
# - Task 3: Collect egg sales and add up the quantities

# Original code starts below

# Mr.Beaver is still busy setting up his house and business and he needs your help.
'''Task 1: What's the codeword?'''
print("****** Task 1: *******")
print()
# Mr.Beaver has kept a list of codewords for entry into his house
# Whoever guesses the code words at the entrance gate, is allowed to enter his house.
# The list of code words are:rainbow, butterfly, sunshine,cupcake
# Mr.Beaver started writing the program but needs your help with completing the code in the if - else statements.
# Uncomment the statements, complete the code and click Run to execute the program
codewords=["rainbow", "butterfly", "sunshine","cupcake"]
guess=input("Enter the codeword: ")
for i in codewords:
 if i==guess:
   print("You are allowed to enter in.")
   break
else:
 print("It is not the correct codeword. Try Again!")
 
'''Task 2: Earn Your Brownie Points'''
print("****** Task 2: *******")
print()
# Mr.Beaver and his family visit the gym regularly. 
# There are four members in his family - Otto, Beth, Bob, Emma
# To ensure that each of them gets to exercise, Mr.Beaver has put a brownie points tally.
# The scores are calculated as follows:
# The brownie points are calculated at the end of the week and each one gets a goodie package, based on their score.
# 5 brownie points for exercising 1 to 3 hrs
# 10 brownie points for exercising 4 to 6 hrs
# Anything more than 6hrs, you get 15 brownie points.
# Can you help Mr.Beaver write a Python program that calculates the brownie points earned by each member in a week.
# Mr.Beaver wants a list that displays the name of the family member, hours worked and brownie points earned.
# Hint: Use append() to create the list like:
# Remember to initialize a list you need to specify it as:
# listname=[]
hours=[]
people=["Otto", "Beth", "Bob", "Emma"]
for i in people:
  print("How many Hours you have exercised, Say Honestly",i)
  hourtime=int(input())
  hours.append(hourtime)
brownie=[]
for i in hours:
  if i<1:
    brownie.append(0)
  elif i>=1 and i<3:
    brownie.append(5)
  elif i>=3 and i<=5:
    brownie.append(10)
  else:
    brownie.append(15)
x=0
for i in people:
  print(i,"has worked",hours[x],"hours and earned",brownie[x],"points")
  x=x+1
'''Task 3: Let’s string them together'''
print("****** Task 3 : *******")
print()
# Mr.Beaver owns a poultry farm where he packs and supplies eggsHe packs in multiples of 5 or 10.
# So the orders for Eg. are: 10 packs of 5 eggs  or 8 packs of 10 eggs.
# The cost is then calculated as $2 per egg.
# The list consisting of the following items is then shared with the customer: [name of the customer, total number of eggs,total cost]
# Write a program to help Mr.Beaver generate the list.
# Remember your program should allow for more than one customer entry.
x=1
egg=[]
while x==1:
  customer=[]
  name=input("Please Enter Your Name to start placing the order")
  customer.append(name)
  pack5_10=int(input("Would you like to purchase a pack of 5 eggs or a pack of 10 eggs\nPress 5 for pack of 5\nPress 10 for pack of 10"))
  if pack5_10!=5 and pack5_10!=10:
    print("Try Again")
    break
  packs=int(input("Enter the quantity of packs You want"))
  eggs=packs*pack5_10
  customer.append(eggs)
  cost=eggs*2
  customer.append(cost)
  print(customer[0],"has placed an order for",customer[1],"eggs and will pay $",customer[2])
  x=int(input("Do you want to place an order again\nPress 1 for yes\nPress 2 for no"))
  egg.append(customer)
sums=0
for i in egg:
  sums=i[1]+sums
print("Eggs sold are",sums)

'''Awesome! You have done a great job using mathematical operations with lists'''