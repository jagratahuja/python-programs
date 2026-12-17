# Program ID: Question 44
# Exercise Type: Character Frequency
# Tasks Included:
# - Task 1: Update the frequency for each character in the input

# Original code starts below

s=input("Enter a string: ")
D={}
for ch in s:
    if ch in D:
        D[ch]+=1
    else:
        D[ch]=1
print("Character frequency:",D)
