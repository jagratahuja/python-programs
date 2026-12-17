# Program ID: Question 25
# Exercise Type: List Index Errors
# Tasks Included:
# - Task 1: Access a list by index and handle invalid positions and non-integer input

# Original code starts below

# Program to handle IndexError when accessing an invalid position in a list

lst = [10, 20, 30, 40, 50]
print("List:", lst)

try:
    index = int(input("Enter the index position to access: "))
    print("Element at index", index, "is", lst[index])
except IndexError:
    print("Error: Index out of range! Valid indices are 0 to", len(lst) - 1)
except ValueError:
    print("Error: Please enter a valid integer for the index!")
