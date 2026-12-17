# Program ID: Question 32
# Exercise Type: Substring After a Character
# Tasks Included:
# - Task 1: Find the first matching position
# - Task 2: Slice the string after the match or report a missing character

# Original code starts below

s=input("Enter a string: ")
ch=input("Enter a character to search: ")
pos=s.find(ch.lower())
if pos!=-1:
    print("Substring on the right side:",s[pos+1:])
else:
    print("Character not found")
