# Program ID: G202
# Exercise Type: Math to Optimize
# Tasks Included:
# - Task 1: Review recursive calls
# - Task 2: Review a recursive factorial example
# - Task 3: Examine the memoization example
# - Task 4: Cache Fibonacci results and print a short sequence

# Original code starts below

import cProfile 
# Have you ever wondered if a function can call itself?
# Let's take a look.

''' Task 1: Recursion '''
print("***** Task 1: *****")
print()
# A recursive function is a function that calls itself during its execution. 
# An example of a recursive function is calculating the factorial of a number.
# Uncomment the statements below and click Run:

# def factorial(n):
#   if n == 1:
#       return 1
#   else:
#      return n * factorial(n-1)
# cProfile.run('print(factorial(10))')

# What exactly happened? 


''' Task 2:  Factorial Recursion '''
print("***** Task 2: *****")
print()
# Modify the above program using the math.factorial function.
# import math
# def factorial(n):
#   if n == 1:
#       return 1
#   else:
#      return n * math.factorial(n-1)
# cProfile.run('print(factorial(5))')

''' Task 3: Memoization '''
print("***** Task 3: *****")
print()
# In Python, memoization optimizes the function by caching its output for later use.
# If a function is memoized, it will be calculated for the first time. 
# Second  time onwards, it will be retrieved from the cache 
# Cache is a storage location for temporary data.
# A cache makes it easy to quickly retrieve data, which helps improve computational speed..
# Memoization is a great technique for codes that require a lot of computation.
# Uncomment the statement below and click Run.
# import sys
# sys.getrecursionlimit()
# memo ={}
# def fact(n):
#   if n in memo:
#       return memo[n]
#   elif n == 0:
#       return 1
#   else:
#       x = fact(n-1) * n
#       memo[n] = x
#       return x
# a = fact(10)
# print(memo)
# b = fact(420)
# cProfile.run('print(memo)')

# In the above code example, we have used a python dictionary data type to cache values and re-use them.
# Modify the program to use the math.factorial() function

''' Task 4:  Memoized Fibonacci '''
print("***** Task 4: *****")
print()
# Have you heard of the Fibonacci series? [Wait for the student to respond]
# A Fibonacci sequence is the number sequence of 0, 1, 1, 2, 3, 5, 8....
# The first two terms are 0 and 1. 
# All other terms are obtained by adding the preceding two terms. 
# So to get to the nth term, you need to find the sum of (n-1)th and (n-2)th term.
# Watch this video to know more: https://www.youtube.com/watch?v=CPTmRSYZupA
# Can you write a fibonacci program using recursion?
# Now modify the program to create a  memoized fibonacci program
# [Hint: Use dictionaries for the cache and recursion]
# def Fibonacci(n):
#   if n<=0:
#     print("Invalid Input")
#   elif n==1:
#     return 0
#   elif n==2:
#     return 1
#   else:
#     return Fibonacci(n-1)+Fibonacci(n-2) 
# for i in range(1,21): 
#   print("fib({}) = ".format(i),Fibonacci(i))


  
fibonacci_cache = {}
def fibonacci_memo(input_value):
   if input_value in fibonacci_cache:
       return fibonacci_cache[input_value]
   if input_value == 1:
           value = 1
   elif input_value == 2:
           value = 1
   elif input_value > 2:          
           value =  fibonacci_memo(input_value -1) + fibonacci_memo(input_value -2)
   fibonacci_cache[input_value] = value
   return value
 
for i in range(1, 20):
    print("fib({}) = ".format(i), fibonacci_memo(i))
''' Awesome!! You did a great job in using math functions to make your code efficient!! '''




