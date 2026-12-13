# Program ID: G301
# Exercise Type: Plotting
# Tasks Included:
# - Task 1: Plan a chart from grade-capacity data
# - Task 2: Draw a bar chart and save it as an image

# Original code starts below

# Have you played the Tongue Twister game? 
# Ready to play one. 
# Try saying the following phrase fast:
# “She sells sea shells in the sea shore “
# Ask the student if they have one they would like to share
# Lets create a tongue twister game in Python.
''' Task 1:  Get the algorithm '''
print("***** Task 1: *****")
print()
# Before we get started take a look at the flowchart.
# The flow chart pictorially represents the flow of the Tongue Twister program.
# Use the flowchart to write down the algorithm.
# The algorithm needs to be plugged in as comments. 
# Note: the graph will be created using the Matplotlib package
# Matplotlib is a package used for creating visuals like graphs using a set of data.





''' Task 2: Using Matplotlib '''
print("***** Task 2: *****")
print()
# To create a graph, in the tongue twister program, you will be using the matplotlib package function.
# Lets see how that works
# Uncomment the statements below and click Run.

# import the matplotlib package
import matplotlib.pyplot as plt
# Create a dictionary for sales across regions
z={"Grade 6":50,"Grade 7":55,"Grade 8":60,"Grade 9":53}
print(z)
# print(dir(plt))
colors=["red",'yellow','blue','cyan']
# Assign the dictionary key and values to variables
keys = list(z.keys())
values = list(z.values())
# Use the bar function to create the bar graph
plt.bar(keys,values,color="red")
# Save the bar graph as a .png file
plt.savefig("Class Capacity.jpg")
plt.show()
# In your repl, click on “Class Capacity.png”  file displayed under files navigation panel
# What did you observe? 
# The pyplot function creates the plotting area for the graph.
# The dictionary has the Grades as the key and student number as the values
# Using this dictionary, we use the bar() function to plot a bar graph.
# Try changing the values in the dictionary and see how the graph changes

''' Excellent!! Your algorithm looks good. You are now all set to create the game!! '''
