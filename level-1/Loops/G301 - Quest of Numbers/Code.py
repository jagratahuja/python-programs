# Program ID: G301
# Exercise Type: Quest of Numbers
# Tasks Included:
# - Task 1: Explore start, stop and step values with range
# - Task 2: Print an odd-number sequence
# - Task 3: List values using a user-entered step
# - Task 4: Find the sum and product of a range
# - Task 5: Iterate over another user-selected range

# Original code starts below

''' Task 1: '''
print()
print("***** Task 1: *****")

for i in range(0,15,1):
 if (i % 2) == 0:
  print(i,"is a even number")
 else:
  print(i,"is a odd number")

print("Python range() example")
print("Get numbers from 0 to 6")
for i in range(6):#between
 print(i)
#pirate
#x=0
##Define a while loop          ##please do not uncomment this line
#while(x <4):
# print(x)
# x = x+1
#0 1, 2 3 4 5 
##Define a for loop            ##please do not uncomment this line
#for x in range(4):
# print(x)


''' Task 2: '''
print()
print("***** Task 2: *****")
for pirate in range(11,20,2):
  print(pirate)

''' Task 3: '''
print()
print("***** Task 3: *****")

numstart = int(input("Enter the starting number: "))
numend=int(input("Enter the ending number: "))
cnt=int(input("Enter the skip count number: "))
for i in range(numstart,numend,cnt):
 print(i)


''' Task 4: '''
print()
print("***** Task 4: *****")
start=int(input("Start number : "))
end=int(input("End number : "))
sum=0
product=1
for pirate in range(start,end,1):
  sum=sum+pirate
  product=product*pirate
print("Sum = ",sum,"\nProduct = ",product)
''' Task 5: '''
print()
print("***** Task 5: *****")
start=int(input("Start number : "))
end=int(input("End number : "))
for i in range(start,end,1):
 if i%2==0:
  print(i**2)
 else :
  print(i**3)





