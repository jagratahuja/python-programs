# Program ID: G201
# Exercise Type: Key Value Pair
# Tasks Included:
# - Task 1: Store book and sample library membership records
# - Task 2: Add members and make a copy of the dictionary
# - Task 3: Remove members and count the remaining records
# - Task 4: Combine section and membership information

# Original code starts below

# Mr.Bumblebee has got a job as a librarian in the neighbourhood community library.
# He has been given the responsibility of renovating the systems of the library.
# He has decided to use Python to create the needed programs.
# Having seen your great work with lists, Mr.Beaver has recommended your name to help Mr.Bumblebee.
# So are you all set?
''' Task 1: Stack it Right '''
print("****** Task 1: ******")
print()
# Mr.Bumblebee wants to create a list of books based on the genre.
# You decide to create a dictionary of books. So what exactly is a dictionary?
# To know more, uncomment the statements below and click Run.
books={"J.K.Rowling":"Philosopher's Stone", "Roald Dahl":"Matilda", "O.Henry":"The Last Leaf"}
for i in books:
  print(books[i],"is written by",i)
# What did you observe?
# Here book is a dictionary which is a collection of data stored in key-value pairs.
# A dictionary is defined by enclosing a comma-separated list of key-value pairs in curly braces ({}). 
# A colon (:) separates each key from its associated value
# In the code that you just executed, the key value pair represented is of an author and their book. 
# For example, J.K.Rowling(key) is the author of the book Philosopher's Stone (value).
# To access an item in the dictionary you need to specify the key.
# For example, to access the book written by Roald Dahl, you need to type:
#print(books["Roald Dahl"])
# If you had to add the book “The Secret Seven” authored by Enid Blyton, you would type:
#books["Enid Blyton"]="The Secret Seven"
# What if you wanted to enter the book details as a set of records? Let's see how that is done.
# Uncomment the statements below and click Run.
bookdetails={"SN1":{"Dr.Seuss":"The Cat in the Hat"},"SN2":{"E. B. White":"Charlotte's Web"}}
print(bookdetails["SN1"]["Dr.Seuss"])
# Here the key SN1 holds a set of values 
# Write a program to create a dictionary of" library members as given in the format(ID,Name,Phone number):
# MN012,Beth,0000000000
# MN890,Noah,0000000001
# MN456,Tia,0000000002
# MN347,Sean,0000000003
# Your program should print the details of all the members
# Hint: Assign a set of values to the membership number
library={"MN012":{"Beth":"0000000000"},"MN890":{"Noah":"0000000001"},"MN456":{"Tia":"0000000002"},"MN347":{"Sean":"0000000003"}}
print(library["MN456"]["Tia"])
''' Task 2:  Add to the Stack '''
print("****** Task 2: ******")
print()
# The popularity of the library is on the rise. 
# Mr.Bumblebee now has to add details of four more members to the list.
# Can you help him?
# To add items to the list, you need to specify the dictionary name, followed by the key, and the value(s). 
# Here is an example to add details of a person named Nita to the members dictionary:
#members["MN598"]="Nita","0000000004"
# Write a program to add the following details to the members dictionary
# MN908,Mita,0000000005
# MN231,Sandra,0000000006
library["MN616"]={"Ayur":"0000000007"}
library["MN990"]={"Sara":"0000000008"}
# Once you have added the members, create a copy of the dictionary.
# A copy of the dictionary can be created using the copy() function
# For example:
#membercopy=members.copy()
library['MN908']={"Mita":"0000000005"}
library["MN231"]={"Sandra":"0000000006"}
print(library)
copycat=library.copy()
print(copycat)
''' Task 3: Pop Hop '''
print("****** Task 3: *******")
print()
# Some of the members of the library are moving to a new town.
# So they have approached Mr.Bumblebee to unsubscribe their membership.
# To remove a key-value pair from the you need to use the pop()  method.
# The pop() method removes the item with the specified key name. 
# For example to remove a member with the key MN234: 
X=library.pop("MN616")
y=library.pop("MN012")
print(library)
# You need to write a program to remove the following library members: 
# Beth -> Membership Number: MN012
# Ayur -> Membership Number: MN616
# Check the length of the dictionary after removing the members. [Hint: Use the len() function]
print(len(library))
''' Task 4: Merge to Surge '''
print("****** Task 4: ******")
print()
# Mr.Bumblebee wants you to create two dictionaries - 
#  1. Details of the different library sections.
#  2. Membership Detail
# Here are the details of the different library sections:
# - Acquisition Section - Receives requests  for new books
# - Classification Section - Subject wise classification of books
# - IT Section - Provides automated,digital Library Service
# - Reference Section - Consists of encyclopaedias, and reference books
# Here are the details of the membership types:
# - Full - Full access to the Library Services
# - Associate - Borrowing rights 
# - Remote - Access to Digital Services
# Mr.Bumblebee then wants you to combine these two dictionaries into one called  Library Details. To combine dictionaries you need to specify it as:
#newdictionary={“Key1”:dictionary1,
#               “Key2”:dictionary2}
section={"Acquisition Section":"Receives requests  for new books","Classification Section":"Subject wise classification of books","IT Section":"Provides automated,digital Library Service","Reference Section":"Consists of encyclopaedias, and reference books"}
membership={"Full":"Full access to the Library Services","Associate":"Borrowing rights","Remote":"Access to Digital Services"}
library={"section":section,"membership":membership}
print(library["section"])


















'''Fantastic!! You designed some really useful dictionaries. Good job!!'''