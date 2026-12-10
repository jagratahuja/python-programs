# Program ID: G102
# Exercise Type: Mystery Unfolded
# Tasks Included:
# - Task 1: Change a message's case, replace text and split the result
# - Task 2: Combine string methods to transform a passphrase
# - Task 3: Handle a repeated kitchen access prompt
# - Task 4: Normalize and handle a workshop signup response

# Original code starts below

''' Task 1: '''
print()
print("** Task 1: **")

txt="Hello, New House Owner!"
txt1=txt.lower()
print("hello")
print(txt1)

txt2=txt1.upper()
print(txt2)

txt3 = txt2.replace("HELLO", "Hi",1)
print(txt3)

x = txt3.split(",")
print(x)


''' Task 2: '''
print()
print("** Task 2: **")
password="Hello My Master, I am your New House."
print(password)
PASSWORD=password.upper()
print(PASSWORD)
WORDPASS=PASSWORD.replace("HOUSE","AppleTree")
print(WORDPASS)
WORD_PASS=WORDPASS.upper().split(",")
print(WORD_PASS)
 
print(password.upper().replace("HOUSE","AppleTree").split(","))
''' Task 3: '''
print()
print("** Task 3: **")

ch=input("Do you want to enter the kitchen? (y/n)")
while ch=="y" or ch=="Y":
 fn=input("Enter your first name: ")
 ln=input("Enter your last name or surname")
 if fn.isupper()==False or ln.isupper()==False:
  print("The first and last name need to be in upper case")
  break
 age=input("Enter your age: ")
 if len(age)<2 or age.isnumeric()==False:
  print("Age has to be double digit")
  break
 cdwrd=input("Enter and set your secret code word you will use to enter the kitchen: ")
 if cdwrd.isspace()==True or cdwrd.islower()==False:
  print("Code word needs to be in lower case and cannot be blank")
  break
 else:
  print("You are set to enter the kitchen")
  break


''' Task 4: '''
print()
print("** Task 4: **")

question=input("Do you want to enrol for the Summer Adventure Workshop (y/n)")
print('Ok')
question_lower=question.lower()
while question_lower=='y':
 name=input("Enter your name: ")
 if name.isupper()==False:
  print("Your name need to be in upper case")
  break
 age=input("Enter your age: ")
 if age.isnumeric()==False:
  print("Age needs to be numeric")
  break
 email=input("Please enter your E-Mail Address: ")
 if email.islower()==False or email.isspace()==True:
  print("E-Mail needs to be in lower case and cannot be blank")
  break
 else:
  print("You have been registered",name.lower())
  break