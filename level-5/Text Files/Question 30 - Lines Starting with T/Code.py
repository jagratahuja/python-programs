# Program ID: Question 30
# Exercise Type: Lines Starting with T
# Tasks Included:
# - Task 1: Read story.txt and display lines that begin with an uppercase T

# Original code starts below

# Program to read story.txt and display only those lines that start with the letter 'T'

f = open("story.txt", "r")
lines = f.readlines()
f.close()

print("Lines starting with the letter 'T':")
print()
found = False
for line in lines:
    if line.strip() != "" and line[0] == 'T':
        print(line, end="")
        found = True

if not found:
    print("No lines start with the letter 'T'.")
