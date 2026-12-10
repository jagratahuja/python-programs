# Program ID: G101
# Exercise Type: FracTioNJuicyFruit
# Tasks Included:
# - Task 1: Compare a signed difference with its absolute value
# - Task 2: Add values from a list and a range
# - Task 3: Compute a duration from a summed distance
# - Task 4: Compare minimum and maximum values across numbers and characters
# - Task 5: Review a commented example for finding the highest of three subject scores
# - Task 6: Review quotient and remainder examples using divmod
# - Task 7: Use divmod to divide trees into rows
# - Task 8: Calculate a power and round a decimal
# - Task 9: Calculate and round a shared bill

# Original code starts below

''' Task 1: '''
print()
print("***** Task 1: *****")

distance_from_origin = 58
distance_travelled = 93
distance_to_go = distance_from_origin - distance_travelled
print(distance_to_go)
print(abs(distance_to_go))


''' Task 2: '''
print()
print("***** Task 2: *****")

#write code here
tot=sum([5638654,52864,628])
print(tot)

tot=sum(range(0,101,5))
print(tot)


''' Task 3: '''
print()
print("***** Task 3: *****")
total_distance=sum(range(0,10,2))
print(total_distance/0.5)


''' Task 4: '''
print()
print("***** Task 4: *****")

print("Check this out!!")
x=56
y=90
z=78
p=max(x,y,z)
s=min(x,y,z)
print(p)
print(s)

print("Here is another one!!")
x="A"
y="a"
z="U"
p=max(x,y,z)
s=min(x,y,z)
print(p)
print(s)

grades = "AABABBACBAABCD"
print(max(grades))


''' Task 5: '''
print()
print("***** Task 5: *****")
#for i in range(5):
  #Grade=int(input("Enter your grade: "))
  #maths=int(input("Enter your maths score"))
  #science=int(input("Enter your science score"))
  #english=int(input("Enter your english score"))
  #print(max(maths,science,english))
''' Task 6: '''
print()
print("***** Task 6: *****")
'''
print(divmod(8,3))
#2,2
print(divmod(11,4))
#2,3
print(divmod(10,2.5))
#4,0
print(divmod(52.2,12))
#4,4.2
'''

''' Task 7: '''
print()
print("***** Task 7: *****")
stud_ask= int(input('How many trees do you want to plant in a row'))
print(divmod(80,stud_ask))

''' Task 8: '''
print()
print("***** Task 8: *****")

print(pow(3,2))
print(round(3.14159,2))


''' Task 9: '''
print()
print("***** Task 9: *****")
total_amount=(187.93*0.2)+187.93
print(round(total_amount/2,2))