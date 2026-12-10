# Program ID: G403
# Exercise Type: Brownie Point
# Tasks Included:
# - Task 1: Calculate field-trip costs for a class
# - Task 2: Check a budget against the DVD rental prices
# - Task 3: Give the player two attempts to unscramble a word

# Original code starts below

# Math πrate and Sam are extremely happy to have completed their quests.
# Now they are aiming for  brownie points.
# Are you ready to help them?


''' Task 1: Field Trip '''
print("***** Task 1: *****")
print()
# A teacher is planning a school trip to a theme park. 
# Write a program to workout the cost of the trip by following the below conditions:
# - Only 30 students are allowed for the trip
# - The cost per student is INR 1200. 
# - For every 10th student you don't take the cost into consideration
total=int(input("Enter the total no. of students: "))
sum=0
if total <=30:
  for I in range(1,total,1):
    price=1200
    sum=sum+price
    if I%10==0:
      sum=sum-1200
  print("The total cost is",sum)
else:
  print("The total no. of students can not be more than 30")



''' Task 2: DVD Rental '''
print("***** Task 2: *****")
print()
# Shreya has just joined a DVD rental club. She pays a monthly membership fee of $4.95, and each DVD rental is $1.95. 
# Shreya is given a budget every month by her parents to rent DVDs. The rental shop has a rule that one cannot rent more than 20 DVDs in a month.
# Write a program that displays the number of DVD's Shreya gets to rent for the budget given to her each month.
budget=float(input("Enter the budget you get each month for DVD"))
tot=budget-4.95
if tot>1.95:
 for i in range(1,21,1):
   tot=tot-1.95
   if tot<1.95:
     break
 print(i)
 if i==20:
   print(tot,"is the amount left as you can't buy more than 20 DVDs")
else:
  print("You can not buy DVD")
 


''' Task 3: Unscramble the Word '''
print("***** Task 3: *****")
print()
# Have you played the "Unscramble the Word" game?
# In this game, a word is jumbled and one has to find the right word.
# Write a program that gives scrambled words and asks the user to type in the right word. The user gets only  two chances to guess .
correct=0
for i in range(2):
  text=input("Scrammble the word: \nnpeunomoturlaspociccroimlisicocanovolosiskoni\n")
  if text=='pneumonoultramicroscopicsilicovolcanokoniosis':
    print('You are correct')
    break
    correct=correct+1
if correct==0:
  print('The correct word is "Pnuemonoultramicroscopicsilicovolcanokoniosis"\nMeaning:\nA lung Disease cause by inhailing sand or dust')

'''Kudos!! You have aced the use of the break and continue keywords in the for loop. Way to go!!'''