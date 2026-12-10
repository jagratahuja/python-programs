# Program ID: G202
# Exercise Type: Compare Closely
# Tasks Included:
# - Task 1: Respond to a selected mood
# - Task 2: Find speed, distance or time from the other two values
# - Task 3: Check and combine theory and lab marks

# Original code starts below

# How do you solve complex calculations or problems? 
# You could use a calculator or take help form a learned person
# You would provide the necessary information to arrive at the solution
# What if you could do this on a computer? Lets Try!
'''-----Task 1: ------'''
print("****Task 1: ****")
print()
# Uncomment the statements and click Run
name = input ("Hi, what is your name? ")
print("It is lovely to meet you ", name)
feeling = int(input("How are you feeling today? Excited =1, Happy = 2, Miserable = 3, Nervous= 4 \n"))
if feeling==1:
  print("Fantastic!! Here is a riddle to keep up the excitement.\n")
  print("What kind of room has no doors or windows?\n ")
  print("Answer: Mushroom")
elif feeling==2:
  print("I am happy too, Yay!!Here is a riddle to keep up the happiness.\n")
  print("Why are teddy bears never hungry?\n")
  print("Answer: Because they are always stuffed")
elif feeling==3:
  print ("I am sorry to hear that you feel miserable. Here is a riddle to cheer you up.\n?")
  print("What is the longest word in the dictionary?\n")
  print("Answer: Smiles, because there is a mile between each “s”")
elif feeling==4:
  print("Hmm. I am sure you will get over it. Here is a riddle to boost your confidence.\n?")
  print("You can hear it, but not touch or see it. What is it? \n")
  print("Answer: Your voice")
else:
  print("Select the correct number. Try again")




'''-----Task 2: Speed, Distance, Time Calculator------'''
print("****Task 2: ****")
print()
# Write a program which calculates the speed or distance or time depending on the inputs provided by the user
# Ask the user what they want to calculate and depending on the response, ask for the required inputs, 
# For example if the user says the speed needs to be calculated, take the distance and time as the input from the user
print("Hi, I am the calculator\nI can solve any speed, distance or time question")
speed_distance_time = int(input("What do you want to calculate\n1 for speed\n2 for distance\n3 for time"))
if speed_distance_time == 1 :
  distance=float(input("Enter the distance\n"))
  times=float(input("Write the time\n"))
  speed=distance/times
  print("The speed is",speed)
elif speed_distance_time == 2 :
  speed=float(input("Enter the speed"))
  time=float(input("Enter the time"))
  print("The distance is ",speed*time)
elif speed_distance_time == 3 :
  speed=float(input("Enter the speed"))
  distance= float(input("Enter the distance"))
  print("The time is",speed/distance)
else:
  print("You have not entered a suitable value\n Try again if u want otherwise I'll go to sleep")


'''-----Task 3: Total Score------'''
print("****Task 3: ****")
print()
# Write a program that takes the Maths theory and Maths lab score. 
# Each of the score cannot be more than 50 
# Calculate the total score and print the result
theory = float(input("Enter your maths theory marks out of 50"))
labster = float(input("Enter your maths lab marks out of 50"))
if theory <= 50 and labster <= 50 :
  print("Total marks- ",theory + labster)
else :
  print("Be sincere and write out of 50")


'''Brilliant! You are really good with decision making programs. Way to go!!'''
input()