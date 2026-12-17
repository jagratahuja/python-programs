# Program ID: Question 29
# Exercise Type: Writing a Short Story
# Tasks Included:
# - Task 1: Write each entered line to story.txt until the user types END on a separate line

# Original code starts below

# Program to create a text file named story.txt and write a short story entered by the user

f = open("story.txt", "w")

print("Enter your short story (type 'END' on a new line to stop):")
while True:
    line = input()
    if line.upper() == "END":
        break
    f.write(line + "\n")

f.close()
print("Story has been written to story.txt successfully.")
