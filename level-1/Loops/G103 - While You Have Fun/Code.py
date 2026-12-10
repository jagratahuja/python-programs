# Program ID: G103
# Exercise Type: While You Have Fun
# Tasks Included:
# - Task 1: Print an expanding pattern
# - Task 2: Print a shrinking pattern
# - Task 3: Combine patterns into a diamond

# Original code starts below

''' Task 1: '''
print()
print("***** Task 1: *****")

i=1
while(i<=5):
 print("*"*i)
 i=i+1


''' Task 2: '''
print()
print("***** Task 2: *****")
i=5
while(i>=1):
  print("*"*i)
  i=i-1

''' Task 3: '''
print()
print("***** Task 3: *****")

print("**Diamond Pattern**")
print()
i=5                          #First Half of the Diamond
d=1
while i>=1:
 print("*"*i+" "*d+"*"*i)
 i=i-1
 d=d+2
i=1                          #Second Half of the diamond
d=9
while (i<=5):
 print("*"*i+" "*d+"*"*i)
 i=i+1
 d=d-2
