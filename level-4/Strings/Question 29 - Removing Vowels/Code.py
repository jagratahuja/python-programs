# Program ID: Question 29
# Exercise Type: Removing Vowels
# Tasks Included:
# - Task 1: Filter out vowels using a lowercase membership test

# Original code starts below

s=input("Enter a string: ")
result=""
for ch in s:
    if ch.lower() not in "aeiou":
        result=result+ch
print("String without vowels:",result)
