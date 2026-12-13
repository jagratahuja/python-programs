# Program ID: G201
# Exercise Type: Loop if you can
# Tasks Included:
# - Task 1: Guess a fixed mystery number
# - Task 2: Repeat a fixed number of iterations
# - Task 3: Add and multiply values until the user enters zero

# Original code starts below

''' Task 1: '''
print()
print("***** Task 1: *****")

NUM=15
mystery_number=0
while mystery_number!=NUM:
  mystery_number=int(input("Enter a number between 10 and 20"))
  if mystery_number<10:
    print("You can not enter number before 10\nThe number is between 10 to 20")
  elif mystery_number>20:
    print("You can not enter number after 20\nThe number is between 10 to 20")
  elif mystery_number==NUM:
    print("Congratulations\nThe number is correct")
  else :
    print("Try again")







''' Task 2: '''
print()
print("***** Task 2: *****")

ctr=1
while(ctr<=3):
 num=int(input("Guess a number between 10 and 20: "))
 if num<10:
  print("Number is lesser than 10")
 elif num>20:
  print("Number is greater than 20")
 elif num==15:
  print("Bingo!! You guessed right!")
  break
 else:
  if ctr==3:
    print("You were not able to guess the correct no.\nThe correct no. was 15")
  else:
    print("Try again!!")
 ctr=ctr+1

''' Task 3: '''
print()
print("***** Task 3: *****")


print("I am the math guy and today I'll give you the sum and product of the numbers you'll tell me between 1 to 100.\nTo stop calculating press 0.")
num=int(input("Enter the number"))
sum=0
product=1
counter=0
while num!=0:
  if num>100 and num<0:
    print("You can not enter the number value more than 100/less than 1")
  else:
    counter=counter+1
    sum=sum+num
    product=product*num
if num==0:
  print("Sum= ",sum,"\nProduct=",product,"\nTotal Numbers=",counter)