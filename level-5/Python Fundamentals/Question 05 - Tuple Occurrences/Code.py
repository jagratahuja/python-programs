# Program ID: Question 05
# Exercise Type: Tuple Occurrences
# Tasks Included:
# - Task 1: Build a tuple from the entered values and count matches for a selected element

# Original code starts below

# Program to input a tuple and count the occurrence of a given element

n = int(input("Enter the number of elements for the tuple: "))
lst = []

for i in range(n):
    elem = input("Enter element " + str(i + 1) + ": ")
    lst.append(elem)

t = tuple(lst)
search = input("Enter the element to count: ")

count = 0
for item in t:
    if item == search:
        count += 1

print("Tuple:", t)
print("Occurrence of '" + search + "':", count)
