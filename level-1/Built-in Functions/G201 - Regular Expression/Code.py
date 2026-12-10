# Program ID: G201
# Exercise Type: Regular Expression
# Tasks Included:
# - Task 1: Search a sample string and check password rules
# - Task 2: Check a name for vowels
# - Task 3: Check a quote for the words This and That

# Original code starts below

''' Task 1: '''
print()
print("***** Task 1: *****")
txt = "HelloWorld"
import re
x = re.search("ow", txt)
print(x)
if x:
 print("Match found")
else:
 print("Match not found")

import re 
p= input("Input your password: ")
x = True
while x:                      # while loop
 if (len(p)<6 or len(p)>20):  # Password length
  break                       # break statement
 elif not re.search('[a-z]',p):  # Lowercase validation
  break
 elif not re.search('[0-9]',p):        
  break
 elif not re.search("[A-Z]",p):       # check for uppercase
  break
 elif not re.search("[$#@]",p):   
  break
 elif re.search(r"\s",p):     #check for whitespace character
  break
 else:
  print("Valid Password")
  x=False
  break
if x:
 print("Not a Valid Password")

print("******* Task 2: *****")

name=input("Enter your name")
if not re.search("[a e i o u]",name):
  print("You have a unique name with no vowels!!") 
else:
  print("You have a lovely name!")
      
print("Task 3:")
print()
print("***** Task 3: *****") 
quote=input("Enter a Quote")
if not re.search("This",quote) and not re.search("That",quote):
  print("You don't have this or that")
else:
  print("You are using this or that")