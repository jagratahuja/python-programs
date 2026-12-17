# Program ID: Question 36
# Exercise Type: Words by Initial Letter
# Tasks Included:
# - Task 1: Count words in story.txt beginning with the chosen letter, ignoring case

# Original code starts below

# Program to count the number of words beginning with a particular alphabet in a text file

letter = input("Enter the alphabet to search for: ")

f = open("story.txt", "r")
content = f.read()
f.close()
print(content)
words = content.split()
count = 0

for word in words:
    if word[0].lower() == letter.lower():
        count += 1

print("Number of words beginning with '" + letter + "':", count)
