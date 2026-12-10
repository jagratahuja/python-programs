# Program ID: G404
# Exercise Type: ATM Machine
# Tasks Included:
# - Task 1: Use a menu to simulate an ATM deposit, withdrawal or balance inquiry

# Original code starts below

# Have you visited  the ATM with your parents? What does an ATM machine do?
# Let's build a program that works like an ATM machine

''' Task 1: ATM Machine '''
print("**** Task 1: ****")
print()
# Write a program that has 4 menu options:
# 1. Deposit
# 2. Withdraw
# 3. Balance
# 4. Quit 
# In the start of the program set a value for the balance.
# You must ensure that when withdrawing the amount is not greater than the balance
# If Deposit or Withdraw options are chosen, remember to display the balance after the actions are performed.

menu = int(input('What would you like to do?\n1 for Deposit\n2 for Withdraw \n3 for Balance \n4 for Quit\n'))
balance = 2078
if menu == 1:
  deposit = int(input('How much money do you want to add? '))
  balance=balance + deposit
  print("Balance=",balance)
elif menu == 2: 
  withdraw = int(input('How much money do you want take away? '))
  if withdraw<=balance:
   balance=balance - withdraw
   print("Balance=",balance)
  else:
    print("This amount is more than your balance")
    print("Balance=",balance)
elif menu == 3:
  print("Your balance is", balance)
elif menu == 4:
  print('Ok! ')
else:
  print('This no. does not stand for any option')



'''You have the concept of variables and if -elif statements in building a real time application, an ATM Machine'''