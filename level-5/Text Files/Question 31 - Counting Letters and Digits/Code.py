# Program ID: Question 31
# Exercise Type: Counting Letters and Digits
# Tasks Included:
# - Task 1: Count uppercase letters, lowercase letters and digits in mydata.txt

# Original code starts below

# Program to read mydata.txt and count capital alphabets, small alphabets and digits

f = open("mydata.txt", "r")
content = f.read()
f.close()
print(content)
capitals = 0
smalls = 0
digits = 0

for ch in content:
    if ch.isupper():
        capitals += 1
    elif ch.islower():
        smalls += 1
    elif ch.isdigit():
        digits += 1

print("Capital alphabets:", capitals)
print("Small alphabets:", smalls)
print("Digits:", digits)
