# Program ID: Question 37
# Exercise Type: Comparing Sort Methods
# Tasks Included:
# - Task 1: Show the new list returned by sorted() and the unchanged input
# - Task 2: Demonstrate the effect of sort() on the original list

# Original code starts below

L=[5,2,9,1,7]
print("Original list:",L)

newL=sorted(L)
print("List after using sorted():",newL)
print("Original list after sorted():",L)

L.sort()
print("List after using sort():",L)
