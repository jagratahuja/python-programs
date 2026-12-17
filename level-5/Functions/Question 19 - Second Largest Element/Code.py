# Program ID: Question 19
# Exercise Type: Second Largest Element
# Tasks Included:
# - Task 1: Track the two largest distinct values and report when a second value is unavailable

# Original code starts below

# Program using a function to find the second largest element in a list

def second_largest(lst):
    largest = lst[0]
    second = None
    for num in lst:
        if num > largest:
            second = largest
            largest = num
        elif num != largest:
            if second is None or num > second:
                second = num
    return second

n = int(input("Enter the number of elements: "))
lst = []

for i in range(n):
    num = int(input("Enter element " + str(i + 1) + ": "))
    lst.append(num)

result = second_largest(lst)
print("List:", lst)
if result is not None:
    print("Second largest element:", result)
else:
    print("No second largest element found (all elements may be the same).")
