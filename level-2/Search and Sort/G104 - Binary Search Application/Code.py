# Program ID: G104
# Exercise Type: Binary Search Application
# Tasks Included:
# - Task 1: Compare user-entered symptom strings with a fixed list as a search exercise

# Original code starts below

from tkinter import *
main=Tk()
main.title("COVID Symptom Detector")
# Imagine you had a program that could detect Covid symptoms
# Lets see how we can create one using binary search.
''' Task 1: Covid Symptoms Detector '''
print("***** Task 3: ******")
print()
# COVID-19 is an infectious disease caused by coronavirus.
# Given below is a list of covid symptoms
covid_symptoms = ["breathing","dry cough","fever","sore throat","loss of smell","loss of taste "]
patient_symptoms=[]
output=""
def check(Event):
  global patient_symptoms
  qwerty=Entry1.get()
  patient_symptoms.append(qwerty)
  Entry1.delete(0,END)
def test():
  global output
  counter=0
  patient_symptoms.sort()
  print(patient_symptoms)
  for i in patient_symptoms:
    var=binary(covid_symptoms,0,len(patient_symptoms),i)
    output=output+i+","
    counter=counter+var
  Label5.configure(text="Symptoms: "+output)
  if counter>=2:
    Label4.configure(text="Visit a doctor immediately")
  else:
    Label4.configure(text="Keep indoors and Take precautionary measures.")
# Write a program that
# - Takes the list of symptoms from the user.
# - Searches for the matching symptoms in the covid list of symptoms
# - If there are 2 or more matching symptoms, ask the user to visit a doctor
# - If there are less than 2 symptoms, ask the user to keep indoors and take precautionary measures.
def binary(list, s, e, search):
    while e<=s:
        mid = s + (e - 1) // 2
        if list[mid] == search:
            return 1
        elif list[mid] > search:
            e=mid-1
        else:
            s=mid+1
    return 0
Label1=Label(main,text="COVID SYMPTOM DETECTOR",justify="center")
Label1.grid(column=0,row=0)
Label2=Label(main,text="Type the symptom and press enter",justify="center")
Label2.grid(column=0,row=1)
Label3=Label(main,text="Click on Result Button once done",justify="center")
Label3.grid(column=0,row=2)
Entry1=Entry(main,justify="center")
Entry1.grid(column=0,row=3)
Entry1.bind("<Return>",check)
Button1=Button(main,text="Result",justify="center",command=test)
Button1.grid(column=0,row=4)
Label4=Label(main,text="",justify="center")
Label4.grid(column=0,row=5)
Label5=Label(main,text="",justify="center")
Label5.grid(column=0,row=6)




''' You have done a great job creating this application'''