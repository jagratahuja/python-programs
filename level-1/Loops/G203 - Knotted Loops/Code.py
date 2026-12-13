# Program ID: G203
# Exercise Type: Knotted Loops
# Tasks Included:
# - Task 1: Work through a parcel delivery scenario
# - Task 2: Track quantities collected from cows
# - Task 3: Process marks and compare grades
# - Task 4: Count passes and compare them with half the class

# Original code starts below

# When you have to send a gift to your friend or relative living in another city, what do you do? 
# One uses the courier service in such scenarios. Can you name some of the courier companies? 
# Lets create a program that will help the courier services personnel, when they accept parcels.
# Are you ready?
'''Task 1: Courier at your Service'''
print("**** Task 1: ****")
print()
# You work with DTDC Courier Services. 
# When accepting the parcel from the customer, you need to ensure that the length and width is not more than 60cm.
# The total weight of the parcel cannot be more than 5 kg
# If any of the above requirements are not met, the parcel needs to be rejected.
# And not more than 2 parcels from a customer can be accepted.
parcel=0
while parcel<2:
  
  length=float(input("enter the length"))
  breadth=float(input("Enter the breadth"))
  weight=float(input("Enter the weight"))
  if length<=60 and breadth<=60 and weight<=5:
    parcel=parcel+1
    print("Your parcel has been accepted",parcel)
  else:
    print("Your parcel has been rejected as it does not fulfil our conditions of our company.")
  parcel_1=int(input("Do you want to continue\n1 to continue\n2 to Exit"))
  if parcel_1==1:
      continue
  else:
      break
    



'''Task 2: At the Dairy Farm'''
print("**** Task 2: ****")
print()
# A farmer records the milk production of a herd of 3 cows. 
# The volume of milk from each cow is recorded only once a day and placed in a container
# At any point, if the total volume of milk crosses 50 litres, then print a message to request  for a new container and don't take any further input
# You decide to write a program to help the farmer.
cows=0
container=0
while cows<3:
  litre=float(input("Enter the milk quantity."))
  container=container+litre
  cows=cows+1
  if container<=50:
    continue
  else:
    print("We would require another container")
    break


'''Task 3: Below or Above the grade'''
print("**** Task 3: ****")
print()
# You are the English teacher for Grade 5.
# Your class consists of 15 students. You need to record the marks scored by each student.
# As you are recording the marks for the subject, you need to calculate the average. If the average at any point goes below 50 , you need to display a message that the marks need to be recalculated and start again.
# To make things easy, you decide to write a Python program.So go ahead!!
students=0
sum=0
while students<=15:
  marks=float(input("Marks scored by student: "))
  students=students+1
  print("Total students till now are",students)
  sum=sum+marks
  average=sum/students
  if average<50:
    print("The average is below 50")
    break
  else :
    print("The average till now is",average)
    continue



'''Task 4: What's the score'''
print("**** Task 4: ****")
print()
# You are the assistant professor, helping in calculating the test scores of students.
# You write a program that will:
# - Ask for the number of students whose score needs to be taken
# - You will keep a counter for the number of pass scores. If the score is between 40 and 100, then it is considered as a pass score
# - If the counter for pass scores is lesser than half of the total number of students, your program will display a message that the total score cannot be displayed.
# - If the counter for pass scores is greater than the half of the total number of students, your program will display the total score.
tot=int(input("How many students marks do you want to calculate: "))
counter=0
pass_=0
sum=0
while counter<tot:
  sums=float(input("Enter the score: "))
  counter=counter+1
  sum=sum+sums
  if sums>39 and sums<=100:
    pass_=pass_+1
if tot/2>pass_:
  print("Total score =",sum)
else:
  print("The total no. of pass scores is less than the half of the total number of students")
    
  
    
input()
'''Wonderful! You have mastered creating multiple ifs within a while loop and set for another challenge. Way to go!!'''