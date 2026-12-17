# Program ID: Question 34
# Exercise Type: Counting Even List Elements
# Tasks Included:
# - Task 1: Count list elements divisible by two

# Original code starts below

n=int(input("Enter number of elements: "))
L=[]
count=0
for i in range(n):
    L.append(int(input("Enter element: ")))
for x in L:
    if x%2==0:
        count+=1
print("Number of even elements:",count)
