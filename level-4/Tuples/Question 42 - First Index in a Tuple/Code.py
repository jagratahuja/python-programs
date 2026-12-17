# Program ID: Question 42
# Exercise Type: First Index in a Tuple
# Tasks Included:
# - Task 1: Check membership before looking up the first matching index

# Original code starts below

T=(10,20,30,40,50,30)
x=int(input("Enter element to search: "))
if x in T:
    print("First occurrence index:", T.index(x))
else:
    print("Element not found in the tuple")
