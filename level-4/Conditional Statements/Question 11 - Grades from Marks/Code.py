# Program ID: Question 11
# Exercise Type: Grades from Marks
# Tasks Included:
# - Task 1: Assign a grade by checking marks against descending thresholds

# Original code starts below

marks=int(input("Enter the marks: "))
if marks>=90:
    print("Grade A")
elif marks>=75:
    print("Grade B")
elif marks>=60:
    print("Grade C")
elif marks>=40:
    print("Grade D")
else:
    print("Fail")
