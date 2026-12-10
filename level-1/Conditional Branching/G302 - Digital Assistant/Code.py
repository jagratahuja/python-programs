# Program ID: G302
# Exercise Type: Digital Assistant
# Tasks Included:
# - Task 1: Check inventory and simulate a product order
# - Task 2: Check information entered for a publishing inquiry
# - Task 3: Suggest activities for a selected destination and itinerary

# Original code starts below

# Have you wished that you could do get tasks done just by a click of button 
# Well, not all tasks can be automated by a click, but there are definitely many that can be achieved by writing robust programs.
# Let us get some created.
'''Task 1: Product Inventory'''
print()
print("*** Task 1: ***")
print()
# You work in the inventory department of an Automobile company.
# You want to write a program that will help in:
# Taking the order quantity from the user and checking if there is enough stock of the item requested. [Hint: Set a value for the stock availability] 
# If there is then take the name, address and phone number from the user and let them know it will be sent to their address in 48 hrs.
# If not let the user know that, the item is not in stock and that they will receive an email once it is in stock
# Ensure that the user enters the name, phone and address
print("Hi, This is from The Jagrat Product Inventery Department of Automobiles")
count=int(input("How many mobiles do you want?"))
if count >= 10 :
  email=input("Please enter your email Address")
  print("Sorry, It is not in stock.\nYou will get an email once it is back in stock")
elif count<10 and count>0 :
  print("The item is in stock.\nYour order will be placed once you provide your name, address and Phone Number")
  Name=input("Name - ")
  address=input("Full Address - ")
  number=int(input("Phone Number - "))
  print("Thanks for your details.\nThe order has been placed and will be delivered in 48 hours")
else :
  print("Please enter a suitable value")
'''Task 2: Publish Me'''
print()
print("*** Task 2: ***")
print()
# You are working in a publishing company and are incharge of checking if the articles submitted by the author are meeting the requirements.
# You need to create a program that will be your assistant and will:
# Check if they have provided their email address and phone number. 
# If yes then, based on the word limit, you need to let the author know which category it would fall into.
# If words is greater than 35000, it would be published as a novel
# If words between 15000 and 35000, it would be published as an ebook
# If words between 2000 and 15000, it would be published as a blog post
# If words between 500 and 2000, it would be published as an FAQ entry
# Anything less than 500, rewrite
print("Hello, This is from 'The Jagrat's Publishing company.\nI am here to check if your book can be published in our company or not")
email=input("Please enter your Email ID")
PHONE=input("Please enter your phone no.")
if email=="" or PHONE=="" :
  print("Please enter a valid email ID/Phone no.")
else :
 count=int(input("Please enter the count of pages in your book."))
 if count>35000 :
  print("It would be published as a novel.")
 elif count>15000 and count<=35000 :
  print("It would be published as a ebook.")
 elif count>2000 and count<=15000 :
  print("It would be published as a Blog Post.")
 elif count>500 and count<=2000 : 
  print("It would be published as a FAQ Entry.")
 else :
  print("Rewrite")


'''Task 3: Virtual Tour Guide'''
print()
print("*** Task 3: ***")
print()
# You have to write a program, which takes the following input from the user and displays the itinerary:
# Place - Dubai or Switzerland
# Days - 2 or 3
# Likes Adventure - Yes or No
# If the user specifies any other choice, display a message asking them to access their website.
# Take a look at details below and create your first virtual assistant program [Hint: Use multiple if statements]
# Dubai 2 Days Trip (Adventurous)
 

# Dubai 2 Days Trip (Not Adventurous)


# Dubai 3 Days Trip (Adventurous)


# Dubai 3 Days Trip (Not Adventurous)


# Switzerland 2 Days Trip (Adventurous)


# Switzerland 2 Days Trip (Not Adventurous) 


# Switzerland 3 Days Trip (Adventurous)


# Switzerland 3 Days Trip (Not Adventurous)


print("Hi, This is your Tour Guide\nI\'ll Guide you the places to visit")
place=int(input("Where do you want to visit\n1 for Dubai\n2 for Switzerland"))
days=int(input("How many days will you stay there\n1 for 2 days\n2 for 3 days"))
Adventure=int(input("Do you want to make your trip Adventurous\n1 for Yes\n2 for No"))
if place==1 and days==1 and Adventure==1 :
  print("Day 1: Skydiving over the Palm and Desert Safari\nDay 2: Hot air balloon flight")
elif place==1 and days==1 and Adventure==2 :
  print("Day 1: Dubai Marina and Souk Visits\nDay 2: Dubai Museum and Dubai Fountain Show.")
elif place==1 and days==2 and Adventure==1 :
  print("Day 1: Skydiving over the Palm, Desert Safari\nDay 2: Hot air balloon flight\nDay 3: Burj Khalifa , Dubai Mall")
elif place==1 and days==2 and Adventure==2 :
  print("Day 1: Dubai Marina and Souk Visits\nDay 2: Dubai Museum, Dubai Fountain Show\nDay 3: Burj Khalifa , Dubai Mall")
elif place==2 and days==1 and Adventure==1 :
  print("Day 1: Rhine Falls\nDay 2: Mount Titlis ")
elif place==2 and days==1 and Adventure==2 :
  print("Day 1: Glass Factory\nDay 2: Lauterbrunnen ")
elif place==2 and days==2 and Adventure==1 :
  print("Day 1: Rhine Falls\nDay 2: Mount Titlis\nDay 3: Mount Jungfrau")
elif place==2 and days==2 and Adventure==2 :
  print("Day 1: Glass Factory\nDay 2: Trummelbach Falls\nDay 3: Interlaken")
else :
  print("This is not a suitable option, Please try again")
  
  
input()
