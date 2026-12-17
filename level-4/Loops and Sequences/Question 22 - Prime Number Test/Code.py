# Program ID: Question 22
# Exercise Type: Prime Number Test
# Tasks Included:
# - Task 1: Count exact divisors and check whether the count is two

# Original code starts below

n=int(input("Enter a number: "))
count=0
for i in range(1,n+1):
    if n%i==0:
        count=count+1
if count==2:
    print("Prime number")
else:
    print("Not a prime number")
