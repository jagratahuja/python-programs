# Program ID: Question 28
# Exercise Type: Calculator with Exception Handling
# Tasks Included:
# - Task 1: Select an arithmetic operation and handle invalid values or division by zero before reporting completion

# Original code starts below

# Program using try, except, else and finally to create a simple menu-driven calculator

print("--- Simple Calculator ---")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

try:
    choice = int(input("Enter your choice (1/2/3/4): "))
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))

    if choice == 1:
        result = num1 + num2
        operation = "Addition"
    elif choice == 2:
        result = num1 - num2
        operation = "Subtraction"
    elif choice == 3:
        result = num1 * num2
        operation = "Multiplication"
    elif choice == 4:
        result = num1 / num2
        operation = "Division"
    else:
        print("Invalid choice!")
        result = None
        operation = None

except ValueError:
    print("Error: Please enter valid numeric values!")
except ZeroDivisionError:
    print("Error: Division by zero is not allowed!")
else:
    if result is not None:
        print(operation + ":", num1, "and", num2, "=", result)
finally:
    print("Calculator program completed.")
