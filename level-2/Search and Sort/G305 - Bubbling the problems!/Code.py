# Program ID: G305
# Exercise Type: Bubbling the problems!
# Tasks Included:
# - Task 1: Define the bubble sort function
# - Task 3: Run the interactive sorting demonstration

# Original code starts below

# Let's learn bubble sort and use it to sort numbers from the user.
'''''' ''''Task 1''' '''''' '''''' ''''''
# Uncomment the function definition line
# This function will be used to bubble sort


def bubble_sort(items):
    #Initialize changes and passes to 0
    changes = 0
    passes = 0
    # Create a variable 'last' and store the len(item)
    last = len(items)
    # Set swap to true
    swapped = True

    while swapped:
        # Set swapped to false for entering the loop
        swapped = False
        # Everytime we enter the loop, pass increases
        passes += 1
        # Loop runs for 0 to last number
        for j in range(1, last):
            if items[j - 1] > items[j]:
                # Can you swap items[j-1] and item[j]?
                items[j - 1], items[j] = items[j], items[j - 1]
                changes += 1
                # We are setting swap to true and increasing changes by 1
                # Uncomment the lines of code
                changes += 1
                swapped = True
                last = j

    print(items)
    print("Number of passes =", passes)
    print("Number of swaps =", changes)


'''''' '''''' '''''' '''''' '''''' '''''' ''''

''' '''''' 'Task 3' '''''' '''''' '''''' '''''' ''

# In this task we will accept the input from the user.
# User will input multiple numbers separated by space

print("Welcome to the Bubble Sort Algorithm in Python!")
# Getting input from user
while True:
    print("Enter as many numbers as you want.\nLeave a space between each one of them")
    # Getting input
    # Get the input to a variable called and as number
    nums = input()
    # Push the numbers to the
    check = [int(i) for i in nums.split() if i.isdigit()]
    # Can you pass the items to bubble_sort function
    if check: bubble_sort(check)
'''''' '''''' '''''' '''''' '''''' '''''' '''''' ''''''
