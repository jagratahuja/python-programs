# Program ID: G303
# Exercise Type: Quest for Challenge
# Tasks Included:
# - Task 1: Print a multiplication table in two ways
# - Task 2: Add sack weights and calculate the cost
# - Task 3: Calculate a trip cost for a group of up to eight children
# - Task 4: Print a repeated-digit pattern

# Original code starts below

''' Task 1: '''
print()
print("***** Task 1: *****")
num=int(input("Enter the number to get its multiplication table"))
counter=0
for i in range(num,num*11,num):
  counter=counter+1
  print(counter,"*",num,"=",i)
  
for i in range(1,11):
  print(i,"*",num,"=",i*num)
''' Task 2: '''
print()
print("***** Task 2: *****")
sack=int(input("Enter the total number of sack"))
tot=0
for i in range(sack):
  weight=float(input("Enter the weight of the sack in kg"))
  tot=tot+weight
cost=sack*300
print("The total cost would be",cost,"\nThe total weight would be",tot,"kg")
  
  

''' Task 3: '''
print()
print("***** Task 3: *****")
kids=int(input("Enter the total number of kids"))
if kids<=8:
  for i in range(kids):
    name=input("ENTER YOUR NAME")
    address=input("ENTER YOUR ADDRESS")
  COST=kids*1500
  print("The total cost is",COST)
else:
  print('You can\'t have more than 8 students')
''' Task 4: '''
print()
print("***** Task 4: *****")
for i in range(1,6,1):
  print(str(i)*i)