# Program ID: G302
# Exercise Type: Alien Coding Encrypt the Message
# Tasks Included:
# - Task 1: Walk through reversing a sample message
# - Task 2: Reverse an input message
# - Task 3: Shift letters in a message using an alphabet string
# - Task 4: Try a second alphabet-based transformation with a fixed word

# Original code starts below

''' Task 1: '''
print("***** Task 1: *****")
print()
print("Algorithm in comments")

txt = "how are you"
rvr = reversed(txt)
text=""
for x in rvr:
 text=text+x
print(text)

''' Task 2: '''
print()
print("***** Task 2: *****")
txt = input("Enter your text to be encrypted.")
rvr = reversed(txt)
text=""
for x in rvr:
 text=text+x
print(text)

''' Task 3: '''
print()
print("***** Task 3: *****")

alphabet="abcdefghijklmnopqrstuvwxyz"
enc=""
message=input("Enter your sentence or word")
for x in message:
 if x in alphabet:
  pos=alphabet.index(x)
  if pos>=25:
   pos=1
   newl=alphabet[pos]
  elif pos==24:
   pos=0
   newl=alphabet[pos]
  else:
   newl=alphabet[pos+2]
  enc=enc+newl
print("The encrypted message is:",enc)


''' Task 4: '''
print()
print("***** Task 4: *****")
import random
message="python"
letters="abcdefghijklmnopqrstuvwxyz"
i=""
for x in message:
  random_letter=random.choice(letters)
  i=i+x+random_letter
print(i)