# Program ID: G301
# Exercise Type: Turtle Race
# Tasks Included:
# - Task 1: Draw a finish line
# - Task 2: Position the turtle racers
# - Task 3: Move the racers and report the winner

# Original code starts below


# Mr.Turtle has been given the task of organizing a "Turtle Race". 
# Mr. Turtle has three participants who are eager to take part in this race: Turtle Tim, Turtle Bob and Turtle Sam.
# Mr.Turtle has broken the program into tasks.
# - Task 1: Draw the finish line
# - Task 2: Create the Turtle participants and set them at the starting line
# - Task 3: Create the finishing line parameters to ensure the name of the winner is displayed in the output terminal

'''Task 1: Here is the Finishing Line'''
print("***** Task 1: *****")
print()
# Mr.Turtle wants you to draw the finishing line  starting at (100,130) 
# With  pensize set to 4, move 150 pixel units forward from the starting position
# Remember to:
# Import the turtle module 
# - Set the turtle speed to 0.
# - Set the background colour to light green
# Ready to get started?
import turtle
t=turtle.Turtle()
t.penup()
t.goto(100,130)
t.pensize(4)
t.speed(0)
turtle.bgcolor("light green")
t.left(270)
t.pendown()
t.forward(150)
t.hideturtle()


'''Task 2:  Who are the participants?'''
print("***** Task 2: ******")
print()
# Mr.Turtle has three enthusiastic participants - Tim, Bob and Sam.
# Uncomment the statements below and observe how Tim is all set at the starting position:

tim = turtle.Turtle()
tim.color('red')
tim.shape('turtle')
tim.penup()
tim.goto(-160, 100)
tim.pendown()

# What did you observe?
# You would have observed that Mr.Turtle has set the following for Turtle Tim:
# - Colour as Red
# - Starting Position as (-160,100)
# - Set the pen to penup() position
# - Mr.Turtle wants you to create the other two participant profiles - Bob and Sam in the similar way. He wants the participants to be 40 pixels apart on the starting position (Hint: You need to adjust the y coordinate)
# - Can you help him?
bob = turtle.Turtle()
bob.color('cyan')
bob.shape('turtle')
bob.penup()
bob.goto(-160, 60)
bob.pendown()

sam= turtle.Turtle()
sam.color('blue')
sam.shape('turtle')
sam.penup()
sam.goto(-160, 20)
sam.pendown()
'''Task 3: Get Set Go!!'''
print("***** Task 3: *****")
print()
# It is time to write the program to get the race started.
# In the program, Mr.Turtle started with a for loop to  ensure that the turtles kept moving towards the finishing line.
# Now within the for loop, he wants you to:
# - Check which of the three turtles crosses the 100th pixel position first. 
# - The program declares it as the  winner and the game stops.
# Here are some hints Mr.Turtle has provided to be used in the program:
# - To calculate the final position use the pos() function. 
# - The pos() function returns the (x,y ) coordinates of the turtle.
# - To move the turtles use the randint() function that is available in the random module/package. 
# - For example: turtle.forward(random.randint(1,5)) will generate a random integer value between 1 and 5, and moves the turtle forward by the random integer value generated.
# Uncomment the statements below, complete the code for the if statements and click Run, to get the Turtle race started
import random
tim.penup()
sam.penup()
bob.penup()
for turn in range(100):
 if tim.pos() >= (100,100): 
   print("Tim Wins!")
   break
 elif bob.pos() >= (100,60):
   print("Bob Wins!")
   break
 elif sam.pos() >= (100,20):
   print("Sam Wins!")
   break
 else:
   tim.forward(random.randint(1,5))
   sam.forward(random.randint(1,5))
   bob.forward(random.randint(1,5))
t.write("Game Over!")

'''Fantastic!! You have have done a great job in creating the turtle race game'''
