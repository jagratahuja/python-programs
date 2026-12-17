# Program ID: Question 50
# Exercise Type: Stack Operations
# Tasks Included:
# - Task 1: Use functions to push, pop, peek and display stack elements and handle an empty stack

# Original code starts below

# Program using functions to perform PUSH, POP, PEEK and DISPLAY operations on a stack

stack = [2,3]

def push(element):
    stack.append(element)
    print(element, "pushed to the stack.")

def pop():
    if len(stack) == 0:
        print("Stack Underflow! Stack is empty.")
    else:
        removed = stack.pop()
        print(removed, "popped from the stack.")

def peek():
    if len(stack) == 0:
        print("Stack is empty. Nothing to peek.")
    else:
        print("Top element:", stack[-1])

def display():
    if len(stack) == 0:
        print("Stack is empty.")
    else:
        print("Stack (top to bottom):")
        for i in range(len(stack) - 1, -1, -1):
            print("  ", stack[i])

# Main menu
while True:
    print("\n--- Stack Operations ---")
    print("1. PUSH")
    print("2. POP")
    print("3. PEEK")
    print("4. DISPLAY")
    print("5. Exit")

    choice = int(input("Enter your choice (1-5): "))

    if choice == 1:
        element = input("Enter the element to push: ")
        push(element)
    elif choice == 2:
        pop()
    elif choice == 3:
        peek()
    elif choice == 4:
        display()
    elif choice == 5:
        print("Exiting program.")
        break
    else:
        print("Invalid choice! Please try again.")
