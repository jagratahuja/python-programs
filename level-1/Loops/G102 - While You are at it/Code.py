# Program ID: G102
# Exercise Type: While You are at it
# Tasks Included:
# - Task 1: Generate multiplication tables using two counter approaches
# - Task 2: Find the average of five inputs
# - Task 3: Iterate through a user-selected range

# Original code starts below

''' Task 1: '''
print()
print("***** Task 1: *****")
num_1=int(input("Enter a number to get it multiplication table"))
counter=num_1
while counter<=num_1*10:
  print(counter)
  counter=counter+num_1
  
num_1=int(input("Enter a number to get it multiplication table"))
counter=1
while counter<=10:
  print(counter,"*",num_1,"=",counter*num_1)
  counter=counter+1
''' Task 2: '''
print()
print("***** Task 2: *****")

tot=0
counter = 1
while counter <=5:
 number=int(input("Write a number"))
 tot=tot+number
 counter=counter+1
print("The computer has tried and got the average\nthe average is",tot/5)

''' Task 3: '''
print()
print("***** Task 3: *****")
print("Hello. I am your hard working computer which does all your work")
s=int(input("Enter your starting no. "))
e=int(input("Enter your ending no. "))
counter=1
while s<=e:
  print(s)
  s=s+3
