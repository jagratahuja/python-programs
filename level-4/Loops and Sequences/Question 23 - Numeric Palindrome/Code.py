# Program ID: Question 23
# Exercise Type: Numeric Palindrome
# Tasks Included:
# - Task 1: Build the reversed integer one digit at a time
# - Task 2: Compare the reversed value with the original number

# Original code starts below

n=int(input("Enter a number: "))
temp=n
rev=0
while n>0:
    digit=n%10
    rev=rev*10+digit
    n=n//10
if temp==rev:
    print("Palindrome number")
else:
    print("Not a palindrome number")
