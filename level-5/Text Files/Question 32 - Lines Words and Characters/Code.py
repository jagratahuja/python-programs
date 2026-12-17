# Program ID: Question 32
# Exercise Type: Lines Words and Characters
# Tasks Included:
# - Task 1: Read mydata.txt and count its lines, words and characters, including line breaks

# Original code starts below

# Program to read a text file and display the total number of lines, words and characters

f = open("mydata.txt", "r")
lines = f.readlines()
f.close()
print(lines)
line_count = len(lines)
word_count = 0
char_count = 0

for line in lines:
    words = line.split()
    word_count += len(words)
    char_count += len(line)

print("Total number of lines:", line_count)
print("Total number of words:", word_count)
print("Total number of characters:", char_count)
