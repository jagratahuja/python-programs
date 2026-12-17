# Program ID: Question 27
# Exercise Type: String Reversal
# Tasks Included:
# - Task 1: Build a new string by placing each character before the previous result

# Original code starts below

s=input("Enter a string: ")
rev=""
for ch in s:
    rev=ch+rev
print("Reversed string:",rev)
