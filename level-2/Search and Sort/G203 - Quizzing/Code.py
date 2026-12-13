# Program ID: G203
# Exercise Type: Quizzing
# Tasks Included:
# - Task 1: Prepare five quiz questions with multiple possible answers
# - Task 2: Search each answer list
# - Task 3: Run the quiz and track the score
# - Task 4: Draw a reward after the quiz

# Original code starts below

# Have you watched or attended quiz programmes?
# What is it that you like the best about these programmes?
# Ready to create one. The key tasks include:
# Task 1: Create five maths quiz questions, which can have more than one correct answer.
# Task 2: Create a binary search function that will search for the user entered answer in the answer list
# Task 3: Create a function to generate the quiz questions
# Task 4:  Create a reward using turtle graphics, to be displayed at the end of the quiz
''' Task 1:  Answer Creation '''

# Create an answer list for each quiz question you intend to ask.
# To start, create the answer list for the following questions:
# - Name a mammal living in the ocean
# -
# -
# - Name a sport in which you use a racquet
# - Name a planet from our solar system
# - Remember the answer list should be in sorted order (ascending)
#
a1 = ["Dolphins", "Otter", "Seals", "Walrus", "Whale"]
a2 = ["blue", "green", "indigo", "orange", "red", "violet", "yellow"]
''' Task 2:  Search the answers '''
a3 = ["Grapefruit", "lemon", "lime", "orange"]
a4 = ["badminton", "squash", "tennis"]
a5 = [
    "Earth", "Jupiter", "Mars", "Mercury", "Neptune", "Saturn", "Uranus",
    "Venus"
]


# Create a binary search function that will search for the user entered answer in the answer list.
def binarySearch(arr, l, r, x):
    while l <= r:
        mid = l + (r - l) // 2
        if arr[mid].lower() == x.lower():
            return 1
        elif arr[mid].lower() < x.lower():
            l = mid + 1
        else:
            r = mid - 1
    return 0


''' Task 3: Generate quiz questions '''

# Create a function to generate the quiz questions.
# The function must also calculate the score.
# [Hint: Create a global variable for calculating the score]
# A variable declared outside of the function or in global scope is known as a global variable. This means that a global variable can be accessed inside or outside of the function.
score = 0


def quiz():
    global score
    q1 = input("Name a mammal living in the ocean")
    q1s = binarySearch(a1, 0, 4, q1)
    score = score + q1s
    q2 = input("Name any one of the colours in the rainbow")
    q2s = binarySearch(a2, 0, 6, q2)
    score = score + q2s
    q3 = input("Name any one citrus fruit")
    q3s = binarySearch(a3, 0, 3, q3)
    score = score + q3s
    q4 = input("Name a sport in which you use a racquet")
    q4s = binarySearch(a4, 0, 2, q4)
    score = score + q4s
    q5 = input("Name a planet from our solar system")
    q5s = binarySearch(a5, 0, 6, q5)
    score = score + q5s


''' Task 4: Reward '''
quiz()
print("Your score is:", score)

import turtle

t = turtle.Turtle()
t.shape("turtle")
t.pensize(4)
t.pencolor("turquoise")
for y in range(0, 6):
    for x in range(0, 4):
        t.left(25)
        t.forward(50)
        t.backward(50)
        t.right(50)
        t.forward(50)
        t.backward(50)
        t.left(25)
        t.forward(30)
    t.backward(120)
    t.right(60)
t.penup()
t.goto(0, 150)
t.write('Awesome')
t.hideturtle()
#e graphics, to be displayed at the end of the quiz.
# The reward could be a star /a snowflake /a flower or anything of your choice.
# Run the quiz program and reward the user.
''' Great!! That was a brilliant quiz. Kudos! '''
