# Program ID: Question 05
# Exercise Type: Discounted Bill
# Tasks Included:
# - Task 1: Subtract the percentage discount from the shopping amount

# Original code starts below

amount=int(input("Enter the shopping amount: "))
discount=int(input("Enter the discount percentage: "))
final=amount-(amount*discount/100)
print("The final bill amount is:",final)
