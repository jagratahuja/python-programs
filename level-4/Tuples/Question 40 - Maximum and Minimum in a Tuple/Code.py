# Program ID: Question 40
# Exercise Type: Maximum and Minimum in a Tuple
# Tasks Included:
# - Task 1: Convert a list of integers to a tuple and find both extremes

# Original code starts below

n=int(input("Enter number of elements: "))
L=[]
for i in range(n):
    L.append(int(input("Enter element: ")))
T=tuple(L)
print("Maximum element:",max(T))
print("Minimum element:",min(T))
