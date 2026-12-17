# Program ID: Question 11
# Exercise Type: Sum of List Elements
# Tasks Included:
# - Task 1: Pass the entered list to a function that returns the sum of its elements

# Original code starts below

# Program using a user-defined function to calculate the sum of all elements of a list

def sum_list(lst):
    total = 0
    for num in lst:
        total = total + num
    return total

n = int(input("Enter the number of elements: "))
lst = []

for i in range(n):
    num = float(input("Enter element " + str(i + 1) + ": "))
    lst.append(num)

result = sum_list(lst)
print("List:", lst)
print("Sum of all elements:", result)
