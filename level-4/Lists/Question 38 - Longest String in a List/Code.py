# Program ID: Question 38
# Exercise Type: Longest String in a List
# Tasks Included:
# - Task 1: Track the first longest string while traversing the list

# Original code starts below

n=int(input("Enter number of strings: "))
L=[]
for i in range(n):
    L.append(input("Enter string: "))

longest=L[0]
for s in L:
    if len(s)>len(longest):
        longest=s

print("Longest string:",longest)
