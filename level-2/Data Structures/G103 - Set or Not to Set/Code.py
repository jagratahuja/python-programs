# Program ID: G103
# Exercise Type: Set or Not to Set
# Tasks Included:
# - Task 1: Find which shapes occur only in one container
# - Task 2: Count vowels with a set
# - Task 3: Add and remove languages and compare sets
# - Task 4: Compare the tools used by two data roles
# - Task 5: Cycle through colours in a Turtle drawing

# Original code starts below

# Look at the container A and container B shared on the teacher's screen.
# Can you identify: 
# - Common items between the two
# - Unique items to each container
# - Items when both containers are combined


''' Task 1: Unique or Not '''
print("***** Task 1: *****")
print()
# In Python, you can use data structures called sets to perform operations like 
# - Combining items
# - Finding common items
# - Identifying unique items
# Uncomment the statements and click Run
containerA = {"circle", "heart", "rectangle","cloud","star","bolt","moon","triangle","smiley"}
print("Container A contains:\n",containerA )

# A set is a collection which is unordered and unindexed. 
# Sets are written with curly brackets.
# Create a similar set for containerB
containerB={"circle","cloud","triangle","arrow","flag","plus"}
print(containerB)
print()
c=containerB-containerA
print(c)
''' Task 2:  Vowel Count ''' 
print("***** Task 2: *****")
print()
# Write a program to count number of vowels using sets in a given string
# The key steps to follow are:
# - Create a set of vowels  
# - Initialize a count variable to 0.
# - Using a for loop, check if the letter in the string is present in the set "vowel".
# - If it is present, the count variable is incremented.
vow={"a","e","i","o","u","A","E","I","O","U"}
count=0
user=input("Enter a word")
for i in user:
  if i in vow:
    count=count+1
print(count)
''' Task 3:  Languages Galore '''
print("***** Task 3: *****")
print()
# Uncomment the statements below and click Run

lang={"Java","Python","C++","C#"}
# Add SQL to the set
lang.add("SQL")
# Add HTML and Perl to the set
lang.update(["HTML","Perl"])
#Number of items in the set

lang.remove("C#")
print("The total number of items :",len(lang))
print(lang)
#Remove C#

# Here is the description to the methods used in the statements
# add() - Adds an item to a set
# update() - Adds multiple items to a set
# len() - Determines how many items a set has
# remove() - Removes an item from the set

# Uncomment the statements below and click Run

lang1={"Java","Python","C++","C#","CSS"}
lang2={"HTML","Perl","CSS"}
print("Union: ",lang1 | lang2)
print("Common: ",lang1 & lang2)
print("Difference: ",lang1 - lang2)

# Here is the description of the operations used in the statements
# | means Union. It displays all items from both sets.
# & means Intersection. It displays items common to both sets
# - means Difference. The difference of the set lang1 from set lang2(lang1 - lang2) is a set of elements that are only in lang1 but not in lang2


''' Task 4: Dat(a)nalyst or Scientist '''
print("***** Task 5: *****")
print()
# Write a program detailing the skill set for a data scientist and data analyst.
# Create a set each for:
# - Data scientist - Python, R, SQL, Scala, Java, Hive
# - Data analyst -  Python, SQL, BI, Excel, Tableau, R
# Display the common skills between the two roles
# Display the skills unique to each role
# Add the following skills to each of the set:
# - Data scientist - Machine Learning, Hadoop
# - Data analyst - Statistics, NoSQL
sci={'Python','R','SQL','Scala','Java','Hive'}
ana={'Python','SQL','BI','Excel','Tableau','R'}
com=sci&ana
dif1=sci-ana
dif2=ana-sci
print(com,dif1,dif2)
sci.update(["Machine Learning","Hadoop"])
ana.update(["Statistics","NoSQL"])
print(sci,ana)

''' Task 5: Mutant Rainbow '''
print("***** Task 5: *****")
print()
# Uncomment the statements below and click Run.

import itertools
import turtle
import random
colors = {"red", "orange", "yellow", "green", "blue", "violet","turquoise"}
turtle.title("Colors")
turtle.bgcolor("black")
for color in itertools.cycle(colors):
  x=random.randint(-150,150)
  y=random.randint(-150,150)
  length=random.randint(10,20)
  thick=random.randint(1,10)
  turtle.penup()
  turtle.goto(x,y)
  turtle.pencolor(color)
  turtle.pensize(thick)
  turtle.pendown()
  turtle.forward(length)
# What did you observe?  
# Which is the set created in the program?  
# Which is the new module that has been imported? 
# The itertools module is used to iterate over data structures. 
# It consists of functions that can be used in a for loop. 
# The cycle() function is used to loop infinitely.
# The above program creates circles of different colors endlessly.
# Modify the program to get the turtle to draw lines across the screen of varying
# - Thickness
# - Color
# - Call it  the “Mutant Rainbow” [Hint: Use turtle.title() function]

''' Wonderful!! That's a great mutant rainbow. '''
