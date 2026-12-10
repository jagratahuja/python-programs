# Program ID: G101
# Exercise Type: While You are Here
# Tasks Included:
# - Task 1: Compare repeated output written with and without a loop
# - Task 2: Count and calculate sums using an incrementing counter
# - Task 3: Count down from 50

# Original code starts below

''' Task 1: '''
print()
print("***** Task 1: *****")

print("Snoopy\n" * 100)

print(1)
print(2)
print(3)
print(4)
print(5)

counter = 1               # initialize a counter variable
while counter <= 5:       # loop condition#repeating
 print("Snoopy")          # code to execute
 counter = counter + 1    # increment the counter


''' Task 2: '''
print()
print("***** Task 2: *****")
counter = 1
while counter<=100:
  print(counter)
  counter=counter+1

counter = 1
sum=0
while counter<=100:
  sum=sum+counter
  counter=counter+1
print(sum)

number_1=int(input("Enter a number"))
counter = 1
sum = 0
while counter<=number_1:
  sum= sum+counter
  counter=counter+1
print(sum)
  
''' Task 3: '''
print()
print("***** Task 3: *****")

counter=50
while counter>0:
  print(counter)
  counter=counter-1