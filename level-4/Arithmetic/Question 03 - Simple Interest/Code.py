# Program ID: Question 03
# Exercise Type: Simple Interest
# Tasks Included:
# - Task 1: Calculate simple interest from the principal, rate and time

# Original code starts below

principal=int(input("Enter the principal amount: "))
rate=int(input("Enter the rate of interest: "))
time=int(input("Enter the time in years: "))
si=(principal*rate*time)/100
print("The Simple Interest is:",si)
