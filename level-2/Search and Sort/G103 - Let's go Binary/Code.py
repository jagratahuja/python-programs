# Program ID: G103
# Exercise Type: Let's go Binary
# Tasks Included:
# - Task 1: Review iterative binary search
# - Task 2: Find a colour with recursive binary search
# - Task 3: Compare the timed binary and linear searches

# Original code starts below

# How do you search for a book in a library?
# You will look through the book stack, either from top to bottom or left to right.
# Take a look at this video: https://www.youtube.com/watch?v=YgVNJ2v9IPA
# This process is called Binary search. Binary stands for two which means dividing a sorted list into two parts and searching
# Lets see how to write programs using binary search.
''' Task 1:  Iterative Binary Search '''
print("***** Task 1: ******")
print()
# Complete the program by following the instructions given in the comments
# Iterative Binary Search.
# It returns location of x in a given list listarr
# l is the starting item position and r is the last.
# if present, else returns -1
# Uncomment the statements, complete the binary function and the program
'''
def binarySearch(arr, l, r, x): 
  while l <= r: 
    mid = l + (r - l) // 2
    if arr[mid] == x: 
      return mid 
    elif arr[mid]<x:
      l=mid + 1 
    else: 
      r=mid-1
  return -1
 
# Create a sorted list each of number and strings/word 
num=[1,3,6,8,11,13,17,20,23,25]
word=["apple","ball","cat","dog","eleplant","frog","giraffe","hippo","imac","jagrat"]
# Call the function to search for a number
numin=int(input("Please enter a number you would like to search"))
func=binarySearch(num,0,len(num)-1,numin)
if func != -1:
  print("The number is present in the list")
  print("The Index is",func)
else:
  print("The number is not present in the list")
# Call the function to search for a string/word
wordin=str(input("Please enter a word you would like to search"))
funct=binarySearch(word,0,len(word)-1,wordin)
if funct != -1:
  print("The word is present in the list")
  print("The Index is",funct)
else:
  print("The word is not present in the list")
# Run the program once complete.
# Try running the program with a  list of numbers as well as strings
# Note: The list must be in a sorted order.
'''
import timeit

colorlist = ["blue", "green", "red", "teal", "turquoise", "white", "yellow"]
''' Task 2:  Recursive Binary Search '''
print("***** Task 2: ******")
print()
# Modify the program you wrote in Task 1, to recursively call the binary search function


def binary(list, s, e, search):
    if e >= s:
        mid = s + (e - 1) // 2
        if list[mid] == search:
            return mid
        elif list[mid] > search:
            return binary(list, s, mid - 1, search)
        else:
            return binary(list, mid, e, search)
    else:
        return -1


color = str(input("Please enter the color you would like to search"))
start = timeit.default_timer()
binarysearch = binary(colorlist, 0, len(colorlist), color)
if binarysearch != -1:
    print("The color is present in the list")
    print("The Index is", binarysearch)
else:
    print("The color is not present in the list")
end = timeit.default_timer()
tt = end - start
print("Time taken through Binary Search is", tt)


def search(inputlist, x):
    for i in range(len(inputlist)):
        if str(inputlist[i]) == str(x):
            return True


user = input("Enter the color you want to search in the list??")
start1 = timeit.default_timer()
var = search(colorlist, user)
if var == True:
    print("Item Present")
else:
    print("Item Not Present")
end1 = timeit.default_timer()
tot = end1 = start1
print("Time taken through Linear Search is", tot)
''' Task 3: Which is faster - linear or binary search? '''
print("***** Task 3: ******")
print()
# Using the color list given below:
#colorlist = ["blue","green","red","teal","turquoise","white","yellow"]
# Write a program asking the user to input the color to search
# Your program must:
# - Use both the linear search and binary search to find the color
# - Compute which of the two search is faster [Hint: Use timeit.default_timer()
''' Awesome!! You have done a great job with the binary search '''
