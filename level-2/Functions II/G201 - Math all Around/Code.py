# Program ID: G201
# Exercise Type: Math all Around
# Tasks Included:
# - Task 1: Try math functions including roots and rounding
# - Task 2: Work with circle measurements and arc length
# - Task 3: Compare execution times for numeric operations
# - Task 4: Compute products and sums across lists

# Original code starts below

# # You have written programs using the standard mathematical operators.
# # The Python Math module allows you to perform advanced operations using built-in functions.
# # Let's explore.

# ''' Task 1:  What's in a function? '''
# print("***** Task 1: *****")
# print()
# # Uncomment the statements below and click Run

import math
print("Square Root Function")
print(math.sqrt(4))
print("Ceil Function")
print(math.ceil(2.0))
print(math.ceil(-6.3))
print("Absolute Value Function")
print(math.fabs(-56.43))
print(math.fabs(9))
print("Factorial")
print(math.factorial(6))
print("Floor Function")
print(math.floor(2.4))
print(math.floor(-6.8))
print("Modulus Function")
print(math.fmod(25, 5))
print(math.fmod(25, 3))
print("Greatest Common Divisor")
print (math.gcd(3, 6))
print (math.gcd(5, 12))
print("Power Function")
print(math.pow(8, 3))
print("Trunc Function")
print(math.trunc(45.99))
print("Value of pi")
print (math.pi)

# # What did you observe? 
# # The math module has built-in functions to perform mathematical operations.
# # In program you just executed, the built-in functions you used are:
# # math.sqrt() - Returns the square root of a number
# # math.ceil() - Rounds a number up to the nearest integer
# # math.fabs() - Returns the absolute value of a number
# # math.factorial() - Returns the factorial of a number
# # math.floor() - Rounds a number down to the nearest integer
# # math.fmod() - Returns the remainder of a number x divided by y
# # math.gcd() - Returns the greatest common divisor of two integers
# # math.pow() - Returns the value of x to the power of y
# # math.trunc() - Rounds off positive or negative numbers
# # math.pi - Returns the value of pi


# ''' Task 2: Slice of the pi(e) '''
# print("***** Task 2: *****")
# print()
# # Create a program that uses the math.pi() function to calculate the:
# # - Area
# # - Circumference
# # - Arc length of an angle
# # Note: An arc of a circle is a "portion" of the circumference of the circle.
# # The length of an arc is simply the length of its "portion" of the circumference.
arc_length = (pi*diameter) * (angle/360)
radius=int(input("Please enter a radius"))
area=math.pi*(radius**2)
circumference=2*math.pi*radius
print(area,"\n",circumference)
angle=int(input("Please enter the angle for the arc length"))
if angle<=360:
   arc=(math.pi*(radius*2))*(angle/360)
   print(arc)
else:
   print("Please enter the value below 360")
# ''' Task 3:  Execution time '''
# print("***** Task 3: *****")
# print()
# # Using mathematical operators, you can find the result of a number raised to the power of a number.
# # The same can be achieved using the pow() function.
# # Which do you think will execute faster?
# # Uncomment the statement below and click Run, to find out.

import timeit
print("Using arithmetic operator")
x=timeit.timeit("10 ** 300")
print(x)
print("Using Math function")
y=timeit.timeit("math.pow(10, 300)", setup="import math")
print(y)

# # Which was faster? 
# # Here you have used the timeit() function from the timeit module, to find the execution speed of a small piece of code.
# # Using the Math module functions, for complex math operations, can help improve execution speed .
# # Uncomment the statements below and click Run.

# ##Using user defined functions
print()
import timeit
def squrt():
 x=float(input("Enter a number:"))
 print("The square root is: ",x**0.5)
 starttime = timeit.default_timer()
 print("The start time is :",starttime)
 squrt()
 print("The time taken is :", timeit.default_timer() - starttime)
 
# ##Using math.sqrt() functions
y=timeit.timeit("math.sqrt(89)", setup="import math")
print("Time taken by sqrt() function: ",y)

# # Here the default_timer() function is used to find the execution speed of the code.
# # Write a program to check the execution speed of calculating the factorial of a number using:
# # - User-defined function
# # - math.factorial() function
# # What is your observation?
def factorial(x):
   num=1
   for i in range(1,x+1):
     num=num*i
   print("The factorial of the number is",num)
starttim=timeit.default_timer()
print(starttim)
factorial(150)
print(timeit.default_timer()-starttim)
a=timeit.timeit("math.factorial(150)",setup="import math")
print(a)
# ''' Task 4: Unravel the List '''
# print("***** Task 4: *****")
# print()
# # Uncomment the statements below and click Run

import math
numlist = [2, 2, 2]
#Return the product of the elements
print(math.prod(numlist))
#Returns the sum of the elements
print(math.fsum(numlist))

# Math functions can work with data structures too.
# Write a program that:
# - Take 10 numbers from the user.
# - If the number is an even stores it in list called “evenlist”
# - If the number is odd, stores it in a list called “oddlist”
# - Displays the sum and product of the even and odd list
evenlist=[]
oddlist=[]
for i in range(10):
  num=int(input("Please enter the number"))
  if num%2==0:
    evenlist.append(num)
  else:
    oddlist.append(num)
print(math.prod(evenlist))
print(math.fsum(evenlist))
print(math.prod(oddlist))
print(math.fsum(oddlist))

''' Great!! You have made a good start with functions. Way to go!! '''