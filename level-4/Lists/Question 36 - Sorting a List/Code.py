# Program ID: Question 36
# Exercise Type: Sorting a List
# Tasks Included:
# - Task 1: Sort an integer list in place

# Original code starts below

n=int(input("Enter number of elements: "))
L=[]
for i in range(n):
    L.append(int(input("Enter element: ")))
L.sort()
print("Sorted list:",L)
