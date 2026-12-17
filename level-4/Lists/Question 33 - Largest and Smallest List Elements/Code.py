# Program ID: Question 33
# Exercise Type: Largest and Smallest List Elements
# Tasks Included:
# - Task 1: Build a nonempty list and find its maximum and minimum

# Original code starts below

n=int(input("Enter number of elements: "))
L=[]
for i in range(n):
    L.append(int(input("Enter element: ")))
print("Largest element:",max(L))
print("Smallest element:",min(L))
