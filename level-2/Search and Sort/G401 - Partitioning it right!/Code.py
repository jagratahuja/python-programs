# Program ID: G401
# Exercise Type: Partitioning it right!
# Tasks Included:
# - Task 1: Review why a list can be divided
# - Task 2: Slice a list into two halves
# - Task 3: Put the split into a reusable function

# Original code starts below

'''''''Task 1: How is it better?'''''''

# Quick sort can divide the list or array into two partitons

# This helps in sorting faster

# Great! Let's learn about partitioning open


'''''''Task 2: Lets separate! '''''''
# Can you split the array into two different arrays?

A = [1,2,3,4,5,6]
a1=A[:len(A)//2]
a2=A[len(A)//2:]
print(a1,a2)
# Use logical method of spilitting it into two different arrays and print it
# The output should look like b=1,2,3 and c=4,5,6
'''''''Task 3: Using Functions! '''''''
# Now let's do it with a function
# Create a function that will split an array into two parts.
D = [1,2,3,4,5,6]


def split_list(d_list): 
  var=len(d_list)//2
  return d_list[:var] , d_list[var:]
b1 , b2=split_list(D)
print(b1)
print(b2)