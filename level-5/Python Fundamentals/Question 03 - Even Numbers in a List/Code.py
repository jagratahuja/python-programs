# Program ID: Question 03
# Exercise Type: Even Numbers in a List
# Tasks Included:
# - Task 1: Build a list of integers and collect its even values in a second list

# Original code starts below

# Program to input a list of numbers and create a new list containing only the even numbers

n = int(input("Enter the number of elements: "))
lst = []

for i in range(n):
    num = int(input("Enter element " + str(i + 1) + ": "))
    lst.append(num)

even_list = []
for num in lst:
    if num % 2 == 0:
        even_list.append(num)

print("Original list:", lst)
print("Even numbers:", even_list)
