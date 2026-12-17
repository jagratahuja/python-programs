# Program ID: Question 14
# Exercise Type: Palindrome Check
# Tasks Included:
# - Task 1: Compare a lowercased string with its reverse to check for a palindrome

# Original code starts below

# Program using a function to check whether a given string is a palindrome or not

def is_palindrome(s):
    s = s.lower()
    reversed_s = s[::-1]
    if s == reversed_s:
        return True
    else:
        return False

string = input("Enter a string: ")

if is_palindrome(string):
    print("'" + string + "' is a palindrome.")
else:
    print("'" + string + "' is not a palindrome.")
