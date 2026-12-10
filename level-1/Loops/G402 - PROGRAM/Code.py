# Program ID: G402
# Exercise Type: PROGRAM
# Tasks Included:
# - Task 1: Review a continue statement example
# - Task 2: Follow a contrasting loop example
# - Task 3: Add the terms of a harmonic series
# - Task 4: Print checkpoints for a trip in ten-minute steps

# Original code starts below

# Math πrate and Sam have been given a problem statement.
# Print all the numbers between 1 to 100 except multiples of 5 using for loops?
# Are you ready to help them?
for i in range(100):
  if i%5==0:
    continue
  else:
    print(i)
  







''' Task 1: To continue or not '''
print("***** Task 1: *****")
print()
# Write a program using the for loop to print all the numbers between 1 to 100, except the multiple of 5 [Hint: Use the for loop]
# Did you do it? Your program must be similar to this:
#i=1
#for i in range(1,100):
#if i%5 != 0:
#  print(i)
# Sam suggests using a new control statement, continue. 
# The statements after the continue statement are skipped, and the next iteration is executed.
# Uncomment the statements below and click Run

#i=1
#for i in range(1,100):
#  if i%5 == 0:
#      continue
#  print(i)

# Analyze the code, and understand what exactly happens

''' Task 2: Anti-Break '''
print("***** Task 2: *****")
print()
# Write a Python program that prints all the numbers from 0 to 6 except 3 and 6.
# Here is the hint: Remember to use 'continue' statement
for i in range(6):
  if i%3==0:
    continue
  print(i)  

''' Task 3: Harmonic Series '''
print("***** Task 3: *****")
print()
# Math πrate and Sam have been able to ace each and every quest.
# The final one is to create a Harmonic number series.  
# Harmonic numbers are described by the formula: (sum of inverses of natural numbers):
# Hn=Hn-1 +1/n
# Harmonic series are used in the field of mathematics as well as physics. For example, if you wanted to know how many record-breaking rainfalls have taken place over a period of  time, then one would use the Harmonic series.
# Write a program to display the n terms of harmonic series and their sum. The series is : 1 + 1/2 + 1/3 + 1/4 + 1/5 ... 1/n terms
user=int(input("Enter the ending number of finding harmonic series: "))
sum=0
for im in range(1,user+1):
  sum=sum+1/im
print(sum)


''' Task 4: Start the timer '''
print("***** Task 4: *****")
print()
# You are going to the museum with your friends. 
# You start from home at 10.00 am. 
# You are really excited and can’t wait to get there. 
# You have set a "Talking Timer" that will keep prompting on your location, after every 10 minutes. 
# You need to write a program that:
# Takes the time to reach the destination as input
# Calculates the number of times the timer will prompt
# .At the time when you should have reached, the "Talking Timer", checks if you found a parking space 
# If yes, it stops the prompt
# [Hint: Keep the time in minutes]
times=int(input("Enter the time for trip in minutes"))
for j in range(0,times,10):
  print('Reminder')
  remind=input('Have you reached your destination')
  if remind=='Yes' or remind=='Ya' or remind=="Of Course, Yes":
    prints=input('Did you succeeded in finding the parking spot')
    if prints=='Yes' or prints=='Ya' or prints=="Of Course, Yes":
      print('Bye! Take Care')
      break

'''Awesome! You have really mastered when to use the break and continue keyword in the loops. Way to go!!'''