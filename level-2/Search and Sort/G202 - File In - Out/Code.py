# Program ID: G202
# Exercise Type: File In - Out
# Tasks Included:
# - Task 1: Read and append to a school supply list
# - Task 2: Append and read subject entries
# - Task 3: Search a stationery inventory for a product

# Original code starts below

# Have you wondered if search algorithms can be used to find text in a file.
# Lets try and use it in our program.
''' Task 1:  File Operations '''
print("***** Task 1: *****")
print()
# Uncomment the statements and click Run.

# Open the file
fo = open("schoolitems.txt", "r")
# Read file content into variable p
p = fo.read()
print(p)
fo.close()

# What did you observe? Can you tell me what each of the functions do?
# In Python, a file operation the steps to follow are:
# - Open a file
# - Read from, write into or append into a file
# - Close the file

# Here are a list of some of the operations
# - open() - Function to open a file. Modes to open - r or w or a
# - read() - Function to read data from a file.
# - write() - Function used to write a string or sequence of characters .
# - close() - Function to close a file.

# Uncomment the statements below, analyze the code and then click Run.

# Open the file
fo = open("schoolitems.txt", "r")
# Read the file details into a list
for line in fo:
    itemlist = line.split(";")
fo.close()
print(itemlist)
fo = open("schoolitems.txt", "a")
# Write data into the file
fo.write(";" + "badge")
fo.close()

# What does the above code do?
# You will notice that the content of the file has been plugged into a list.
# This approach is useful when trying to search for a particular item in a file.
''' Task 2: Subject Details '''
print("****** Task 2: *****")
print()
# Write a program to enter your subject and marks using file operations.
# Note: The text file has been created for you named - subject.txt
# Hint: Open the file in append (a) mode to enter details
file = open("subject.txt", "a")
for i in range(5):
    sub = input("Enter the subject and the marks seperated by a space")
    file.write(sub + ";")
file.close()
file = open("subject.txt", "r")
read = file.read()
print(read)
file.close()
''' Task 3: Stationery Product Inventory '''
print("****** Task 3: *****")
print()
# Write a program using file operations where you:
# Search for the item in the given Stationery Product Inventory (itemdetails.txt)
# If the item is available, then display the details of the item
# If the item is not available, add the details to the file
# Hint: Read the contents of the file into a list and use a search algorithm to find the item in the list
item = open("itemdetails.txt", "r")
for i in item:
    li = i.split(";")
item.close()


def search(list, x):
    for i in list:
        if x in i:
            print("the item is available")
            return 0
        else:
            print("the item is unavailable")
            return -1


put = input("Enter the item you want from this stationary shop")

s = search(li, put)
# print(s)
if s == -1:
    f = open("itemdetails.txt", "a")
    f.write(put + ";")
    f.close()
''' Great!! You have really gotten a hang of the file operations. Way to go!! '''


