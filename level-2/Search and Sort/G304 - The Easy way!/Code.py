# Program ID: G304
# Exercise Type: The Easy way!
# Tasks Included:
# - Task 1: Ask how many student records to enter
# - Task 2: Gather the records and sort them in reverse order
# - Task 3: Display the sorted entries

# Original code starts below

'''''''Task 1'''''''''''''
print("The Teacher's App")

# Uncomment the line of code. Here we are getting the number of students

n = int(input('How many student record you want to store?? ')) 
''''''''''''''''''''''''''''''

'''''''Task 2: Looping it!'''''''''''''

# Create an empty list called 'ls'
# We will add student information to the list
ls=[]
# Now we will use the loop to accept the input for the number of students.
# Uncomment the lines of code
for i in range(0, n): 
    
    # Take combined input name and  
    # percentage and split values  
    # using split function. 
    x,y = input("Enter the student name and it's percentage: ").split() 

    # Now we need to append x and y to the list ‘ls’
    # Can you try it out on your own?
    ls.append((x,y))
# The list needs to be sorted
# We will use the sort function to sort elements
# Uncomment the line
ls=sorted(ls,reverse=True)
# Reverse sorts the array in descending order
# print(x,y)
''''''''''''''''''''''''''''''

'''''''Task 3: Printing it out!'''''''''''''


# Create a loop to print the values
for i in ls:
  print(i[0],i[1])
# print name and marks stored in  
    # second and first position  
    # respectively in list of tuples.

''''''''''''''''''''''''''''''