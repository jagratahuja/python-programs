# Program ID: G103
# Exercise Type: Know the Format
# Tasks Included:
# - Task 1: Compare named, numbered and automatic format fields
# - Task 2: Add a hobby to a short formatted profile
# - Task 3: Fill in role-model and personal profile templates

# Original code starts below

''' Task 1: '''
print()
print("***** Task 1: *****")

txt1 = "Hi I am {name}, and am {age} years old".format(age = 15, name="Avery")
print(txt1)
#"Hi I am ______ (name), and am _______ (age) years old"
txt2 = "Hi I am {0}, and am {1} years old".format(15,"Ria")
print(txt2)
txt3 = "Hi I am {}, and am {} years old".format("Ria",12)
print(txt3)

txt = "For only {price} dollars!"
print(txt.format(price = 25))
txt = "For only {price:.2f} dollars!"
print(txt.format(price = 25.3684))
txt = "The temperature today is {} degrees celsius."
print(txt.format(-2))


''' Task 2: '''
print()
print("***** Task 2: *****")
h=input("enter your hobby")
txt1 = "Kabir is {} years old and studies in {} grade in his hometown {}". format(11,7,"Delhi")
txt2 = "One of Kabir's hobbies is {} and he spends 1 hour everyday trying to master it".format(h)
txt3 = "He wishes to become {} once he grows up and serve the {}".format("singer or a scienctist","studio or lab")
print(txt1)
print(txt2)
print(txt3)


''' Task 3: '''
print()
print("***** Task 3: *****")
print("")

role="My Role Model is {}. He is a very famous {}. He has done many {} missions. After the {} of a spacecraft, he promised to launch the same spacecraft in the {} year and they succeeded. I have seen many {} and {} on my role model".format("Abdul Kalam","scientist","space","failure","next","movies","videos")
print(role)

#first doubt
#Why are there different colours for different words and how are the assigned.
#second Doubt

name=input("Enter Your Name: ")
classes=input("Enter your class: ")
hobby=input("Enter your hobby: ")
color=input("Enter a colour")
flower=input("Enter your favourite flower")
text="Hello, I am {0} studying in grade {1}. I like to {2}. My favourite colour is {3} and my favourite flower is {4}.".format(name,classes,hobby,color,flower)
print(text)
