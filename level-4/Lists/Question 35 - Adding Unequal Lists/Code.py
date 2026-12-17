# Program ID: Question 35
# Exercise Type: Adding Unequal Lists
# Tasks Included:
# - Task 1: Add corresponding elements of two lists
# - Task 2: Append the unmatched tail of the longer list

# Original code starts below

l1=[9,8,7,6,5,4,3,2]
l2=[9,8,7,6,5,4,3,2,1,10,11,12,13,14]
l=[]

if len(l1)>len(l2):
    big,small=l1,l2
else:
    big,small=l2,l1

for i in range(len(big)):
    if i<len(small):
        l.append(l1[i]+l2[i])
    else:
        l.append(big[i])

print(l1)
print(l2)
print(l)
