# Program ID: G102
# Exercise Type: Magic Trail
# Tasks Included:
# - Task 1: Compare calls with and without a default argument
# - Task 2: Use a function to compare two entered numbers
# - Task 3: Calculate factorials in a repeatable prompt
# - Task 4: Select a random Magic 8 Ball response

# Original code starts below

''' Task 1: '''
print()
print("***** Task 1: *****")

def func(x=1):
 y0 = x+ 1
 y1 = x * 3
 y2 = y0 ** 3
 print("Value of y0 is: ", y0)
 print("Value of y1 is: ", y1)
 print("Value of y2 is: ", y2)
print("Values without arguments")
func()
print()
print("Values with arguments")
func(3)

''' Task 2: '''
print()
print("***** Task 2: *****")
number=int(input("Enter the first number"))
number2=int(input("Enter the second number"))
def num_finder(num,num2):
  if num==num2:
    print("The number are same")
    return "0"
  else:
    return str(max(num,num2))
''' Task 3: '''
print()
print("***** Task 3: *****")
x=1
def factorial(number):
  answer=1
  for i in range(1,number+1):
    answer=answer*i
  return answer
    

while x==1:
  x=int(input("Do you want to find factorial of a number\nPress 1 if you want to\nPress 2 to exit"))
  if x==1:
    num=int(input("What is the number you want to get the factorial of??"))
  else:
    break
  print(factorial(num),"is the factorial of the number",num)
    

''' Task 4: '''
print()
print("***** Task 4: *****")

import random
def answers(ch):
  if ch==1:
   print("It is certain")
  elif ch==2:
   print("Good outlook")
  elif ch==3:
   print("Most likely")
  elif ch==4:
   print("Reply hazy") 
  elif ch==5:
   print("Cannot predict now")
  elif ch==6:
   print("Concentrate and ask again")
  elif ch==7:
   print("My reply is no")
  elif ch==8:
   print("Very doubtful")
  elif ch==9:
   print("Better not tell you now")
  elif ch==10:
   print("Dont count on it")
  elif ch==11:
   print("As I see it, Yes")
  elif ch==12:
   print("Without a doubt")
  elif ch==13:
   print("Try again")
  else:
   print("Ask again later")
def magic8ball():
  question=input("What is your question?")
  x=random.randint(1,14)
  answers(x)
y=1
while y==1:
  y=int(input("Do you want to ask a question\n1 for yes \n2 for no"))
  if y==1:
    magic8ball()
  