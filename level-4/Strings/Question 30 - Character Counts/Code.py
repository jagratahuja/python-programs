# Program ID: Question 30
# Exercise Type: Character Counts
# Tasks Included:
# - Task 1: Classify each character and update the corresponding counter

# Original code starts below

s=input("Enter a string: ")
uc=lc=dg=0
for ch in s:
    if ch.isupper():
        uc+=1
    elif ch.islower():
        lc+=1
    elif ch.isdigit():
        dg+=1
print("Uppercase letters:",uc)
print("Lowercase letters:",lc)
print("Digits:",dg)
