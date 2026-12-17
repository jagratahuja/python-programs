# Program ID: Question 49
# Exercise Type: Stack Push
# Tasks Included:
# - Task 1: Push elements onto a list-backed stack and display them from top to bottom

# Original code starts below

# Program to implement the PUSH operation on a stack using a list

stack = []

def push(element):
    stack.append(element)
    print(element, "pushed to the stack.")

def display():
    if len(stack) == 0:
        print("Stack is empty.")
    else:
        print("Stack (top to bottom):", end=" ")
        for i in range(len(stack) - 1, -1, -1):
            print(stack[i], end=" ")
        print()

while True:
    print("\n--- Stack PUSH Operation ---")
    print("1. PUSH")
    print("2. Display Stack")
    print("3. Exit")

    choice = int(input("Enter your choice (1/2/3): "))

    if choice == 1:
        element = input("Enter the element to push: ")
        push(element)
    elif choice == 2:
        display()
    elif choice == 3:
        print("Exiting program.")
        break
    else:
        print("Invalid choice!")
