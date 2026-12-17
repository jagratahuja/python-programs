# Program ID: Question 35
# Exercise Type: Numbered File Lines
# Tasks Included:
# - Task 1: Read story.txt one line at a time and display line numbers and a final count

# Original code starts below

# Program to read a text file line by line and display each line with proper formatting

f = open("story.txt", "r")

print("Contents of story.txt (line by line):")
print("=" * 50)

line_number = 1
line = f.readline()
while line:
    print("Line", line_number, ":", line, end="")
    line_number += 1
    line = f.readline()

print()
print("=" * 50)
print("Total lines read:", line_number - 1)

f.close()
