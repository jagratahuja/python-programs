# Program ID: G302
# Exercise Type: Quest of strings
# Tasks Included:
# - Task 1: Print the individual characters of a string of digits
# - Task 2: Print each letter of a name with an added separator
# - Task 3: Count occurrences of a chosen character
# - Task 4: Check that an email input has one at-sign
# - Task 5: Check a username for a dollar sign or hash

# Original code starts below

''' Task 1: '''
print()
print("***** Task 1: *****")

text = "01234567890"
for c in text:
 print(c)

''' Task 2: '''
print()
print("***** Task 2: *****")

print("**** Your Challenge *****")
name=input("Enter your name: ")
for c in name:
 print(c,end="@")
 print(c)


''' Task 3: '''
print()
print("***** Task 3: *****")
word = str(input("enter a word"))
counter=0
character=str(input("enter a charcter to find"))
for p in word:
  if p==character:
    counter=counter+1
print(counter,"is the number of times this character has occured")
  
  
  
  
  
''' Task 4: '''
print()
print("***** Task 4: *****")
email=input("Please enter your email address to register for the fun event.\n")
counter=0
for i in email:
  if i=='@':
    counter=counter+1
if counter==1:
  print('Your email id is valid.')
else:
  print('Your email id is not valid')
    
''' Task 5: '''
print()
print("** Task 5: **")

username=input("Enter a username contaning $ or #")
counter=0
for i in username:
  if i=='$' or i=='#':
    counter=counter+1
if counter>=1:
  email=input('enter your email id') 
else:
  print('Please enter a valid username')