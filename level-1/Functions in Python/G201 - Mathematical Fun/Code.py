# Program ID: G201
# Exercise Type: Mathematical Fun
# Tasks Included:
# - Task 1: Test whether a number is odd or even
# - Task 2: Find a least common multiple
# - Task 3: Find a highest common factor
# - Task 4: Print a multiplication table up to a chosen bound
# - Task 5: Check whether a number is prime

# Original code starts below

# Are all functions user defined?
# Does Python come with its built-in functions?
# Let's check it out

''' Task 1:  Odd or Even '''
print("***** Task 1: *****")
print()
# Uncomment the statements and complete the program to 
# - Accept a number 
# - Evaluate whether it is odd or even.

# Function to calculate if a number is odd or even
def Evenodd(num):
 if(num%2==0):
   print(num," is an even number")
 else:
   print(num," is an odd number")
 
# Accept the number from user
num1=int(input("Enter a number: ")) 
# Call the function
Evenodd(num1)

# In the program you just executed can you identify : 
# - a built-in function 
# - a user-defined function
# What is the difference? 
# Built-in functions are those that are already defined in Python libraries. 
# User-defined functions are those that you define in your program and call them as required. 
# Here print() is a built-in function and find_Evenodd() is a user-defined function. 

''' Task 2:  What’s the LCM? '''
print("***** Task 2: *****")
print()
# Do you know what LCM is? 
# LCM stands for Least Common Multiple. 
# The LCM of two integers a and b is The smallest positive integer that is divisible by both "a" and "b".
# For example to find the  LCM of 4 and 6.
# - First lets list the multiples of 4 and 6
# - Multiples of 4 are: 4, 8, 12, 16, 20, 24.. and so on.
# - Multiples of 6 are: 6, 12, 18, 24.. and so on. 
# - Common multiples of 4 and 6 are simply the numbers that are in both the lists: 12, 24, 36..and so on.. 
# Create a function to find the LCM of two numbers. 
# Here are the steps to follow:
# - Create a function called compute_lcm () that takes two arguments x, y.
# - Find  the greater of the two arguments and assign it to a variable greater_var. 
# - Increment greater_var by 1, till both, greater_var % x  and greater_var % y is not equal to 0.
# - If greater_var % x  and greater_var % y is equal to 0, then the LCM is greater_var
number=0
def lcm(x, y):
 if x > y:
     greater = x
 else:
     greater = y
 while(number==0):   
   if((greater % x == 0) and (greater % y == 0)):
     lcm = greater
     break
   greater += 1
 return lcm     
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
print("The L.C.M. of", num1,"and", num2,"is", lcm(num1, num2))


''' Task 3:  What's the HCF? '''
print("***** Task 3: *****")
print()
# Can you create a similar function to calculate the HCF (Highest Common Factor)? 
# Note: HCF is the greatest number that is a factor of two (or more) other numbers.

def hcf(x, y): 
  if x > y: 
      smaller = y 
  else: 
      smaller = x 
  for i in range(1,smaller + 1): 
      if((x % i == 0) and (y % i == 0)): 
          hcf = i 
  return hcf 
num1 = int(input("Enter first number: ")) 
num2 = int(input("Enter second number: ")) 
print("The H.C.F. of", num1,"and", num2,"is", hcf(num1, num2))


'''Task 4:  Multiplication Functionalized '''
print("***** Task 4: *****")
print()
# Create  a function 
# - Takes a number as an input from the user
# - Prints the multiplication table for the number.

def table(num,num1):
 for i in range(1,num1+1):
  print(num, "x", i, "= ", i*num)
num2=int(input("Enter the number for which the multiplication table: ")) 
num3=int(input("Enter a number till which it needs to be generated: "))
table(num2,num3)


'''Task 5: Is it a prime number?'''
print("***** Task 5: *****")
print()
# Write a Python function that takes a number as a parameter and checks if the number is prime or not.
# Note: A prime number is a positive integer with only two factors: one and itself

def prime(n):
   if (n==1):
       return False
   elif (n==2):
       return True
   else:
       for x in range(2,n):
           if(n % x==0):
               return False
       return True            
num=int(input("Enter a number: "))
print(prime(num))


'''Great!! You have made great progress with user-defined functions.'''