# Program ID: Question 26
# Exercise Type: Missing File Handling
# Tasks Included:
# - Task 1: Read the requested file or report that it could not be found

# Original code starts below

# Program to handle the exception when opening a file that does not exist

filename = input("Enter the filename to open: ")

try:
    f = open(filename, "r")
    content = f.read()
    print("File contents:")
    print(content)
    f.close()
except FileNotFoundError:
    print("Error: The file '" + filename + "' does not exist!")
