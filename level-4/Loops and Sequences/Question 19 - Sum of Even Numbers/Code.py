# Program ID: Question 19
# Exercise Type: Sum of Even Numbers
# Tasks Included:
# - Task 1: Accumulate the even numbers in a range with step two

# Original code starts below

n=int(input("Enter a number: "))
sum=0
for i in range(2,n+1,2):
    sum=sum+i
print("The sum of even numbers up to",n,"is:",sum)
