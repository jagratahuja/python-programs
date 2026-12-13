# Program ID: G401
# Exercise Type: Ultimate Challenge
# Tasks Included:
# - Task 1: Print a repeated number sequence up to the requested bound
# - Task 2: Print growing and shrinking patterns

# Original code starts below

''' Task 1: '''
print()
print("***** Task 1: *****")

num_end=int(input("Enter the ending number"))
for jagrat in range(1,4,1):
  for i in range(1,num_end+1):
    print(i,end=' ')
  print()

''' Task 2: '''
print()
print("***** Task 2: *****")

for jagrat in range(1,10):
  for i in range(1,jagrat+1):
    print('*',end=" ")
  print()


for jagrat in range(10,0,-1):
  for i in range(1,jagrat):
    print('*',end=" ")
  print()

