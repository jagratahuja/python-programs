# Program ID: G302
# Exercise Type: Tongue Twister
# Tasks Included:
# - Task 1: Prompt for a tongue twister, count its words and save a bar chart

# Original code starts below

# Using the algorithm created in Node 1, create the tongue twister program.
# Textual analysis is a way of gathering information from text.
# It involves interpreting trends and patterns to obtain relevant insights from data.
# It is used in the field of natural language processing, that deals with the interaction between computers and humans using the natural language.

''' Task 1:  Get the tongue twisting  '''
print("***** Task 1: *****")
print()
# Creates  the program using the algorithm created in the previous node.
# Hint: Create a function to keep a count of the word usage.
#  Use the matplotlib package to create the graph
#  Use the following tongue twisters to start with:
# - she sells seashells by the seashore with the see-saw
# - round the rugged rock the ragged rabbit ran
# - betty bought some butter the butter was bitter
# - peter potter put a poodle in his peanut butter
import random
con=["s","r","b","p"]
value={"s":["she","sells","sea", "shells","shore","see","saw"],"r":["round","rugged","rock","ragged","rabbit","ran"],"b":["betty","bought","butter","bitter"],"p":["peter","potter","poodle","peanut"]}
constant=random.choice(con)
values=value[constant]
print(values)
twist=input("Try to make a tongue twister using the help box given in the above statement")
words=twist.split(" ")
ans={}
for i in words:
  if i in ans.keys():
    ans[i]=ans[i]+1
  else:
    ans[i]=1
print(ans)
import matplotlib.pyplot as pvp
keys=ans.keys()
values=ans.values()
pvp.bar(keys,values)
pvp.savefig("Tongue Twister.jpeg")



''' Excellent!! Your tongue twister has really got my tongue twisting!! '''