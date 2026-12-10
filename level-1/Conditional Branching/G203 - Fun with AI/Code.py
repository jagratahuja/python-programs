# Program ID: G203
# Exercise Type: Fun with AI
# Tasks Included:
# - Task 1: Simulate a robot conversation about school and games
# - Task 2: Ask and check simple geometry questions

# Original code starts below

''' Task 1: '''
print()
print("***** Task 1: *****")

print("hello, my name is Games Robot.")
name=input("What is your name?\n")
print("Well, it is nice to meet you ",name)

day=input("What day is it today? ")
print("Thanks ",name, "now I remember it is ",day,".")

today=int(input("So are you at school today? 1=yes 2=no :"))
if today==1:
 lesson=int(input("Are you studying computer science today? 1=yes 2=no"))
 if lesson==1:
  print("Great, I like computers, I'll help you!")
 else:
  print("Aww, I hope you get to study computer science soon. You know I love coding.")
elif today==2:
 print("It would have been fun to be at school")
else:
 print("Looks like you did not pick the correct choice. Anyways lets keep talking.")
 print("Lets play a game ", name)
 num=int(input("I'm thinking of a number between 1 and 10 and you have to take a guess. What's your first guess?"))
 if num==7:
  print("Yay you guessed it!")
 else:
  if num>7 or num<7:
   print("I'll give you one more chance to guess.")
   num1=int(input("Guess again?"))
   if num1==7:
    print("Yay!You guessed correct")
   elif num1<7:
    print("That was low. The number was 7")
   else:
    print("That was high. The number was 7")
  else:
   print("Sorry. Wrong Guess")



''' Task 2: '''
print()
print("***** Task 2: *****")
print("Hi, I am the mental math guy.\nI will ask you some math question")
ans_5=int(input("How many sides does a pentagon has?\nEnter in Numeral.\n"))
if ans_5==5 :
  print("Correct")
elif ans_5!=5 :
  print("Incorrect")
else :
  print("Enter a Numerical Value")
ans_180=int(input("What is the sum of the angles in a triangle?\n"))
if ans_180==180 :
  print("Correct")
elif ans_180!=180 :
  print("Incorrect")
else :
  print("Enter a Numerical Value")

ans_3=int(input("How many angles are there in a triangle?\n"))
if ans_3==3 :
  print("Correct")
elif ans_3!=3 :
  print("Incorrect")
else :
  print("Enter a Numerical Value")