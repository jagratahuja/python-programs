# Program ID: Question 04
# Exercise Type: Largest and Smallest Elements
# Tasks Included:
# - Task 1: Compare the entries of a nonempty list to find its largest and smallest values

# Original code starts below

# Program to input a list of numbers and display the largest and smallest element

n = int(input("Enter the number of elements: "))
lst = []

for i in range(n):
    num = int(input("Enter element " + str(i + 1) + ": "))
    lst.append(num)

largest = lst[0]
smallest = lst[0]

for num in lst:
    if num > largest:
        largest = num
    if num < smallest:
        smallest = num

print("List:", lst)
print("Largest element:", largest)
print("Smallest element:", smallest)
