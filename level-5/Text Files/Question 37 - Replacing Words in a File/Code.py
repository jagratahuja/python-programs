# Program ID: Question 37
# Exercise Type: Replacing Words in a File
# Tasks Included:
# - Task 1: Replace occurrences of the entered text in story.txt and display the saved result

# Original code starts below

# Program to read a text file, replace every occurrence of a given word
# with another word, and display the modified content

old_word = input("Enter the word to replace: ")
new_word = input("Enter the replacement word: ")

f = open("story.txt", "r")
content = f.read()
f.close()
print(content)
modified_content = content.replace(old_word, new_word)

f = open("story.txt", "w")
f.write(modified_content)
f.close()

print("\nModified content:")
print("-" * 50)
print(modified_content)
print("Word replacement completed successfully.")
