# Program ID: G202
# Exercise Type: Break the Flow
# Tasks Included:
# - Task 1: Track the cost of a limited number of items
# - Task 2: Simulate the time needed for an oven to heat
# - Task 3: Simulate spending down a store balance

# Original code starts below

''' Task 1: '''
print()
print("***** Task 1: *****")
items=0
sum=0
while items<=10:
  product=int(input("Enter the value of the product.\n"))
  sum=sum+product
  print("The total price till now is",sum)
  items=items+1
  num=int(input("Do you want to continue?\n1 for continue\n2 for Exit"))
  if num==1:
    continue
  elif num==2:
    print("The total price is",sum)
    break
  else:
    print("I am not sure what it means")
   
  
if items>10:
  print("You can go to the normal counter.\nItems having quantity more than 10 are not accepted in this express counter.")
  

''' Task 2: '''
print()
print("***** Task 2: *****")
oven=350
current_oven=120
min_2=10
counter=0
while current_oven<=350:
  counter=counter+2
  current_oven=current_oven+min_2
print("The time we need to wait is",counter,"minutes")

''' Task 3: '''
print()
print("***** Task 3: *****")
store=1000
while store>=0:
  price=float(input("Enter the price of the item"))
  store=store-price
  print("The amount left in your gift card is",store,'dollars')
  YesORNo=int(input("Do you want to proceed?\n1 to continue\n2 to Exit"))
  if YesORNo==1:
    continue
  elif YesORNo==2:
    print("The total amount left in your gift card is",store,'dollars')
    break
  else:
    print("I am not sure what does it means")
if store<0:
  print("Your gift card amount is finished\nYou need to pay the rest amount",price+store)
