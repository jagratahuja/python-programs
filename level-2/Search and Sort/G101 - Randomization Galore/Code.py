# Program ID: G101
# Exercise Type: Randomization Galore
# Tasks Included:
# - Task 1: Compare values using membership tests
# - Task 2: Choose random list entries and time the search demonstrations
# - Task 3: Review how to repeat the timing with lists of different sizes

# Original code starts below


# What do you do in a treasure hunt?
# You have used the re.search() function available in the re package to search for basic strings.
# But how do we search within large data? Let's check out some searching techniques.


''' Task 1:  Membership Operation '''
print("***** Task 1: *****")
print()
# Searching for an item in a data structure is a very common operation.
# Uncomment the statements below:

# Membership operator in
if "blue" in ['orange', 'green', 'blue']:
 print("True")
else:
 print("False")
# Membership operator not in
if "t" not in "stackroute":
 print("Not present")
else:
 print("Present")  

# The most simple way to search for an object is to use Membership Operators (in and not in).
# The operators in and not in determine whether a given object is present in a collection.
#  - in : Returns True if the object is present in the data structure.
#  - not in : Returns True if the object is not present in the data structure.
# Here are two lists:
List_A=[10,12,19,20,123,13,14,15,17]
List_B=[13,16,17,18,19,20] 
# Write a program to:
# Search the common item in the given lists A and B.
# Add the common item  to a list called common_list
common_list=[]
uncommon_list=[]
for i in List_A:
  if i in List_B:
    common_list.append(i)
  else:
    uncommon_list.append(i)
print(common_list)
print(uncommon_list)
''' Task 2: Random Search '''
print("***** Task 2: *****")
print()
# How do you search for an item in your backpack? 
# You might just put your hand into it, pick an item at random.
# If it is not the item, then you put it back, and repeat the process. 
# This example is similar to a random search.
# Uncomment the statements and observe the result.
import timeit
import random
def find(listt, value):
 while True:
   random_element = random.choice(listt)
   if random_element == value:
     return random_element
   else:
     return 0
start=timeit.default_timer()
print(start)
print(find(List_A,17))
current=timeit.default_timer()
end=current-start
print(end,"\n")
start1=timeit.default_timer()
print(start1)
print(find(List_B,20))
current1=timeit.default_timer()
end1=current1-start1
print(end1)
# What does the above code do? 
# The function loops until some item chosen at random matches the value given as input.
# Modify the above program, by:
# - Including a list, say of fruits
# - Using the find() function to randomly search for an item
# - Check the execution time (Hint: Use timeit.default_timer() function)
# Note: Random search works well for a small data set.

''' Task 3: Random search across lists '''
print("***** Task 2: *****")
print()
# Modify the program written in Task 2, to include two lists, with a varying number of items.
# Apply the random search algorithm using the two lists.
# Observe the time taken for the search.
# What did you observe?

''' Great!! You have made good progress with search algorithms. Way to go!. '''

