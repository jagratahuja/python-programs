# Program ID: Question 24
# Exercise Type: File Cleanup with Finally
# Tasks Included:
# - Task 1: Write and read a sample text file and close the file in a finally block

# Original code starts below

# Program to open a text file, perform read/write using exception handling,
# and use finally to ensure the file is closed

f = None
try:
    f = open("sample.txt", "w")
    f.write("This is a sample text file.\n")
    f.write("Created using exception handling.\n")
    f.write("The finally block ensures the file is closed.\n")
    print("Data written to sample.txt successfully.")
    f.close()

    f = open("sample.txt", "r")
    print("\nContents of the file:")
    content = f.read()
    print(content)
except IOError:
    print("Error: An error occurred while accessing the file!")
finally:
    if f is not None:
        f.close()
    print("File operation completed. File has been closed.")
