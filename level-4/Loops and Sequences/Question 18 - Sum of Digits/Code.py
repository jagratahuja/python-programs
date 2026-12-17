# Program ID: Question 18
# Exercise Type: Sum of Digits
# Tasks Included:
# - Task 1: Extract and add digits until no digits remain

# Original code starts below

n=int(input("Enter a number: "))
sum=0
while n>0:
    digit=n%10
    sum=sum+digit
    n=n//10
print("The sum of the digits is:",sum)
