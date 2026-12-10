# Program ID: G402
# Exercise Type: Sort it out!
# Tasks Included:
# - Task 1: Partition a list around a pivot and sort its partitions recursively

# Original code starts below

# Welcome to the Quick Sort Algorithm
# Here we will complete tasks one by one
'''''' 'Task 1: Sorting it out!' ''''''


def partition(arr, low, high):
    i = (low - 1)
    pivot = arr[high]  # pivot element
    for j in range(low, high):
        # If current element is smaller
        if arr[j] <= pivot:
            # increment
            i = i + 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return (i + 1)


def quickSort(arr, low, high):
    if low < high:
        # index
        pi = partition(arr, low, high)
        # sort the partitions
        quickSort(arr, low, pi - 1)
        quickSort(arr, pi + 1, high)


# Main code

arr = [
    29, 39, 37, 80, 75, 69, 41, 50, 52, 91, 19, 79, 72, 33, 61, 32, 14, 22, 82,
    78
]
# Create a variable n for lenght of the array
n = len(arr)
quickSort(arr, 0, n - 1)
print("Sorted array is:")
for i in range(n):
    print(arr[i], end=" ")
