# Program ID: G102
# Exercise Type: Anonymous Conditions
# Tasks Included:
# - Task 1: Choose a numeric result from a condition
# - Task 2: Check for a leading space in a password prompt
# - Task 3: Filter digit strings
# - Task 4: Collect key-value pairs and extract values

# Original code starts below

# Lambda functions can be used to return values based on conditional logic.
# This is done using the if- else statement in a lambda function.
# Let's take a look.

'''Task 1:  Check the conditions'''
print("***** Task 1: *****")
print()
# Uncomment the statement below and click Run
lambdatest = lambda x: x*2 if x < 3 else x
num = 2
print(lambdatest(num))
# What did you observe?
# In the above code snippet, the lambda function checks if the number passed as an argument is lesser than 3
# If yes, then the number passed as the argument is multiplied by 2
# If not, then the number is returned as is.
# Write a program to :
# - Take the number as an input from the user.
# - Check if the number is divisible by 3. If yes, multiply the  number with 5, else multiply the number with 3. 
num1=int(input("Enter a number"))
div= lambda x: x*5 if x%3==0 else x*3
print(div(num1))
''' Task 2: All about passwords '''
print("***** Task 2: *****")
print()
# Write a program that accepts the password from the user.
# If the password starts with a space, then ask the user to enter again.
# The user gets three chances to key in the password.
# Hint: use the function startswith() to check the password starts with a space. Here is an example of using the function:
#x="Perl"
#if x.startswith("P")==True:
#  print("Awesome")
x=3
sp= lambda x: 1 if x.startswith(" ") else 0
while x>=1:
 password=input("Enter the password for accessing the secret and the secured databases and the files")
 pas=sp(password)
 if pas==1:
   print("Try Again")
   x=x-1
 else:
   print("Correct Password, but I will not share the secret and the secured databases and the files")
   break
''' Task 3: Filter funnel '''
print("***** Task 3: *****")
print()
# Write a program that:
# - Takes an original string consisting of numbers and alphanumeric strings. For example: str1 = "leaf 15 plant 8 9 flowers 7 buds 56 21 shrubs 21 5"
# - Filters the numbers out of the string and stores them in a list
# - Displays the final list of numbers
str1 = "leaf 15 plant 8 9 flowers 7 buds 56 21 shrubs 21 5"
list1=str1.split(" ")
ans=list(filter(lambda x: x.isdigit(),list1))
print(ans)
''' Task 4: Tinker Bell '''
print("***** Task 4: *****")
print()
# “Tinker Bell” school has decided to give extra classes in Maths for students who have scored less than 60.
# Write a program that:
#  - Takes the name and marks of student 
# - Creates the list of students who would need extra classes
# - Hint 1: Use list and dictionaries 
# - Hint2: You can loop through both keys and values, by using the items() method. For example:
#for x, y in mydict.items():
#  print(x, y)
dict={}
l=[]
while True:
  name=input("Please Enter the name of the student")
  mark=int(input("Please Enter the maths marks of the corresponding student out of 100"))
  dict[name]=mark
  cont=int(input("Do you want to continue\nPress1 to continue\nPress 2 to exit"))
  if cont==2:
    break
for n,m in dict.items():
  if m<=60:
    l.append(n)
print(l)


    


'''Great!! You are becoming a pro in using lambda functions.'''
