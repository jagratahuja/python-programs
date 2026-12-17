# Program ID: Question 45
# Exercise Type: Dictionary Key Search
# Tasks Included:
# - Task 1: Check that a key exists before retrieving its value

# Original code starts below

D={1:"Apple",2:"Banana",3:"Mango"}
k=int(input("Enter key to search: "))
if k in D:
    print("Value:",D[k])
else:
    print("Key not found")
