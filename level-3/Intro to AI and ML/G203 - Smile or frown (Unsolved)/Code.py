# Program ID: G203
# Exercise Type: Smile or frown (Unsolved)
# Project Components:
# - Plan libraries, settings and data
# - Outline the prediction function
# - Plan views for the interface
# - Outline how to assemble the application

# Original code starts below

'''Before the tasks'''

# What applications have you made using Tkinter?
# What is a widget in Tkinter?
# Where do you place these widgets?

'''Task 1: Setting things up'''

# We want to create a tkinter application which uses the ML model trained earlier. 
# This app will
  # Take text as input
  # Display a smiling emoji if the text is positive
  # And display a sad emoji if the text is negative
# We will use the following widgets: 
  # Label
  # Entry
  # Button
# We will arrange them as in the image given below.

# We’ll call the 4 widgets given in the image as following: 
  # lbl_result: the label with text
  # lbl_resultimg: the label with image
  # ent_text: the entry widget
  # btn_submit: the submit button

# Let’s start by importing the required libraries. 

#import tkinter as tk
#from PIL import ImageTk, Image
#from model import sentiment_classification

# Tkinter is required to create the application. 
# PIL is required to handle the images. 
# We will also import the function that we defined in our main.py file. 
# What was the functionality of the function sentiment_classification?
# Now we will create our window and set its properties. 

#window = tk.Tk()
#window.title("Make me happy, make me sad")
#window.resizable(width = False, height = False)

# We also need to load all three images that are required. 
# Loading images for tkinter is slightly different than loading images for other libraries. 
# We first need to load an image and then convert it into a PhotoImage object. 
# This PhotoImage object can then be used in tkInter. 
# We will load three images from the img folder: 
  # sad.jpg for the sad emoji
  # happy.jpg for the happy emoji
  # And question.jpg which will be displayed at the start. 
# These images are saved in the img folder
# Uncomment and complete the code given below. 

#img_sad = ImageTk.PhotoImage(Image.open('img/sad.jpg'))
#img_happy = <code to load happy.jpg>
#img_question = <code to load question.jpg>

# Great! Now we are ready to start writing code for our app. 

'''Task 2: Prediction function'''

# We want to do following things when the user clicks the submit button: 
  # Save the text from the entry widget. 
  # Use the sentiment_classification() function to predict its label.
  # Update the text in lbl_result
  # Update the image in lbl_resultimg
# To do all this, we will use the command attribute of the button. 
# Command attribute calls a function when the button is clicked. 
# We need to write the command function before we create the button widget. 
# Let’s define a function called prediction. 

#def prediction():
 
# We will save the text entered by the user using the get() method of the ent_text object. 
  
  #text = ent_text.get()

# How can we classify the string saved in text as positive or negative?
# Great! Let’s call the function and save the output in a variable called result. 

  #result = sentiment_classification(text)

# Now we need to update the text and the image in our tkinter app. 
# To update the text, we will save the result in the text attribute of lbl_result. 

  #lbl_result["text"] = result

# To update the image, 
  # We need to check the value of the result
  # And save the correct image in the image attribute of lbl_resultimg

# Uncomment and complete the code given below.
  #if <check if result is positive>:
    #<save img_happy in the image attribute>
  #elif <check if result is negative>
     #<save img_sad in the image attribute>

# Now the command function for the Submit button is complete. 

'''Task 3: Creating frames'''

# What do you mean by the acronym GUI?
# In this task, we will use tkinter to create a GUI for our app using tkinter. 
# What were the 4 widgets that we decided to include in our app? 

# These widgets will be visible in our app, but we will use two frame widgets also. 
# What is the function of a frame widget?
# We will use
  # frm_entry to arrange the ent_text and btn_submit
  # and, frm_result to arrange lbl_result and lbl_resultimg
# Let’s first create frm_result. 
# Create a frame with the window as its master widget. 

#frm_result = tk.Frame(master = window)

# Create two labels with frm_result as master: 

  # lbl_result: with text attribute set to “Enter text below”. 
  # lbl_resultimg with image attribute set to img_question. 

#lbl_result = tk.Label(master = frm_result, text = 'Enter text below.')
#lbl_resultimg = <label with image set to img_question>

# Now arrange these labels using the grid() method.
# What are the two parameters you provide to the grid function?
# If you want to arrange lbl_result on top and lbl_resultimg below it, what should be their row and column values? 

#lbl_result.grid(row = 0, column = 0)
#<code to arrange lbl_resultimg in the grid>

# We have now created frm_result, let us write code for frm_entry. 

# Create a frame with a window as its master widget. 

#frm_entry = <code to create a frame>

# Create an entry widget with frm_entry as its master and its width = 30.

#ent_text = <code to create an entry widget>

# What was the name of the function that would get called when the submit button gets clicked?
# Create a button widget: 

#btn_submit = tk.Button(master = frm_entry, text = 'Submit', width = 10, command = prediction)

# Now we need to arrange the button and the entry widgets horizontally using grid(). 

# What will be their row and column values? 

# Write your code below. 

#<code to arrange ent_text in the grid>
#<code to arrange btn_submit in the grid>

# We have now created the two frames

'''Task 4:  Completing the app'''

# We now need to arrange the two frames using the grid() method. 
# What will be the row and column values of frm_entry and frm_result if we want  to arrange them vertically with frm_entry on top? 
# Write your code below. 

#<code to arrange frm_result in the grid>
#<code to arrange frm_entry in the grid>

# At last, we need to start the main loop of the window. 

#window.mainloop()

# We have now completed our app. 
# You may now run and test it!
