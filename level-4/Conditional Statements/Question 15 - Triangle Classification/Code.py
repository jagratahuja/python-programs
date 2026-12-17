# Program ID: Question 15
# Exercise Type: Triangle Classification
# Tasks Included:
# - Task 1: Check all three triangle inequalities
# - Task 2: Classify valid triangles by comparing their sides

# Original code starts below

a=int(input("Enter first side: "))
b=int(input("Enter second side: "))
c=int(input("Enter third side: "))
if a+b>c and a+c>b and b+c>a:
    if a==b and b==c:
        print("Equilateral triangle")
    elif a==b or b==c or a==c:
        print("Isosceles triangle")
    else:
        print("Scalene triangle")
else:
    print("Not a triangle")
