# Program ID: Question 28
# Exercise Type: String Palindrome
# Tasks Included:
# - Task 1: Compare a string with its reversed slice

# Original code starts below

s=input("Enter a string: ")
if s==s[::-1]:
    print("The string is a palindrome")
else:
    print("The string is not a palindrome")
