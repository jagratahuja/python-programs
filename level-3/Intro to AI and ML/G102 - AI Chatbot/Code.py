# Program ID: G102
# Exercise Type: AI Chatbot
# Project Components:
# - Start a rule-based dialogue
# - Ask for and store a name
# - Handle the affirmative branch
# - Handle the other responses

# Original code starts below

#What is AI?
#Have you ever spoken to Alexa or Google Mini?
#What are the questions you frequently ask?
#Do you want to build a simple AI that will talk to you?
#Perfect, Let’s get coding.


''' Task 1: AI basics  '''
#How do you introduce yourself?
#Can you give me a few “I am...” statements
#There are many “I am” statements one can form, either by introducing their names or to tell how they feel.
#Let us build an AI system that understands “I am ” statements.
#The AI system doesn’t work on its own, or intelligently make decisions.
#Ask the user to enter an 'I am Statement'
print("Please enter a I am..... Statement")
#Do you remember the data structure in which we have key value pairs?
#Create an empty dictionary
values={}

var=False
#initialize a variable condition to false


''' Task 2:Get the name'''
#initialize a loop which checks if the condition is false
  #ask the user to tell about themselves
while var==False:
  string=input("Tell me about yourself")
  if ((string.split(" "))[:2]) == ["I", "am"]:
    ans=input("Is that ur name (Y/N)")
    if ans=="Y":
      values["name"] = (string.split(" ")[2])
      print("Nice to meet you ")
    else:
      Age=input("Is that ur age (Y/N)")
      if((string.split(" "))[3:5])==["years","old"]:
        values["age"] = (string.split(" ")[2])
        print(" You are",str(values["age"])," Nice to meet you")
      
      
      
    #check with the user if what they have entered is a name, and store the answer.

# ''' Task 3:  If yes?'''
    #Write a conditional statement to check if the user response is a yes?

    #Uncomment the below line
      #values["name"] = (string.split(" ")[2])
      #Let us use the string concatenation to get the user’s name in a statement.
      #use the name in a statement.

''' Task 4:  If no?'''
  #What if it's not a name?
  #Could it be age?
  #Check if it’s age.
  
    #If yes then let us store the age in the dictionary under the key age, using the split function.
    

    #What is the index of the age in the statement “I am <age> years old”
    #Let us use the string concatenation to get the user’s name in a statement.



#Points to ponder
     #Is AI as intelligent, as we are?
     #What is it exactly are we doing here?
     #Is the rule based system updating or changing on its own?
     #Will the rule based system respond to any other question other than its name?

