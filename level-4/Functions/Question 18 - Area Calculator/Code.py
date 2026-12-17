# Program ID: Question 18
# Exercise Type: Area Calculator
# Tasks Included:
# - Task 1: Call the appropriate area function for a circle, rectangle or triangle based on a menu choice

# Original code starts below

# Program to define separate functions to calculate the area of a circle, rectangle
# and triangle, and call the appropriate function based on the user's choice

def area_circle(radius):
    area = 3.14159 * radius * radius
    return area

def area_rectangle(length, breadth):
    area = length * breadth
    return area

def area_triangle(base, height):
    area = 0.5 * base * height
    return area

print("--- Area Calculator ---")
print("1. Circle")
print("2. Rectangle")
print("3. Triangle")

choice = int(input("Enter your choice (1/2/3): "))

if choice == 1:
    r = float(input("Enter the radius of the circle: "))
    print("Area of the circle =", area_circle(r))
elif choice == 2:
    l = float(input("Enter the length of the rectangle: "))
    b = float(input("Enter the breadth of the rectangle: "))
    print("Area of the rectangle =", area_rectangle(l, b))
elif choice == 3:
    base = float(input("Enter the base of the triangle: "))
    height = float(input("Enter the height of the triangle: "))
    print("Area of the triangle =", area_triangle(base, height))
else:
    print("Invalid choice!")
