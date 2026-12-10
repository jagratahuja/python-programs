# Program ID: G201
# Exercise Type: Data visualization using word clouds
# Project Components:
# - Review word-frequency visualization
# - Generate a word cloud from sample text
# - Define a helper that uses an image mask
# - Load two text files and write the corresponding images

# Original code starts below

'''Before the tasks'''

# What did we use as data in our previous machine learning models?
# What are some ways in which we can represent our data graphically?

'''Task 1:  Understanding word clouds'''

# Look at the images given below.

# What do you think is a word cloud?
# A word cloud is a visual representation of text data.
# They are usually created using a large body of text. 
# The importance of each is shown with font size or color.
# Python has a library called wordcloud which can be used to create word clouds. 
# Uncomment the following line to import the required functions from the library. 

from wordcloud import WordCloud, STOPWORDS

# The program will store the word cloud image in PNG format.
# For that, we will use PIL (Python Imaging Library).
# Uncomment the below line to import PIL.

from PIL import Image

# We will use the numpy library to give a shape to our word cloud.
# Uncomment the line below to import numpy.

import numpy as np

'''Task 2:  Basic word cloud.'''

# Let’s start by creating a simple word cloud. 
# We will use a simple string with repeated words. 

text= "I love love love python python"

# To create a word cloud we need to create an instance of the WordCloud object. 
# We will use the following parameters: 
  # width : 200
  # height : 200
  # background_color : white
# Uncomment the code given below: 

wcloud=WordCloud(width=200, height=200, background_color='white')

# Then we use the generate() function and send our string as input. 

wcloud.generate(text)

# We have generated the word cloud. But we still need to export it to an image. 
# Uncomment this code to export the word cloud to the file wcloud.png. 

wcloud.to_file("wcloud.png")

# You can check out the word cloud by opening the file wcloud.png.
# Now it’s your turn to personalize your own word cloud!
# Use your own text and change the values of the parameters as you like to create a new word cloud. 

'''Task 3: Give it a shape'''

# We created a wordcloud from a string in the previous task.
# Now let us create one from a file containing multiple sentences. 
# We will create the word cloud in the shape of a cloud.
# We will use the image cloud.png to do this. 
# Open the image and see its shape. 
# We are going to create a function which:
  # Takes a string and a file name as inputs.
  # Creates a word cloud from the string, in the shape of a cloud.
  # Saves the word cloud as an image with the given file name. 

def generate_cloud(string, filename):

# To give a shape to our word cloud, we will use the mask attribute while creating our WordCloud object. 
# A mask is created by converting an image into a numpy array. 
# Uncomment the line below to create a mask.

  maskarry=np.array(Image.open("cloud.png"))

# Which parameters of the WordCloud() function have we used before?
# In this function call, we will also use the following parameters:
  # background_color: to specify the colour 
  # mask: to give a shape to our word cloud
  # max_words: to specify the maximum number of words in our word cloud.
  # stopwords: a list of words which can be excluded

# We have created a maskarray earlier. 
# We can use 200 as the maximum number of words. 
# We have imported a list of stop words called STOPWORDS from the wordcloud library.
# Uncomment the following statements to generate the word cloud in a specific shape.

  cloud = WordCloud(background_color="white", max_words=200, mask=maskarry,stopwords=set(STOPWORDS))
  cloud.generate(string)
  cloud.to_file(filename)

# We have now defined our function for creating cloud shaped word clouds. 

'''Task 4: Calling the function''' 

# In this task, we will use the generate_cloud() function to create our own word clouds. 

# What are the parameters of the generate_cloud() function?

# We will use the text of a speech given by Barak Obama. 
# The text is saved in the file obama.txt. 
# Open the file and guess which words will be most prominent in the word cloud.
# To use the function, we need to: 
  # Open the file in Python
  # Save the text as a string
  # Call the function with the text and a name for the image file. 
# Uncomment the code given below. 

obama_file = open('obama.txt', 'r')
obama_text = obama_file.read()
generate_cloud(obama_text, 'obama_cloud.png')

# Run this code and open the newly created file obama_cloud.png. 
# Which words are most prominent here?
# Now you can write your own code to: 
  # Create a word cloud from Donald Trump’s speech which is saved in trump.txt.
  # And, save it in the file trump_cloud.png. 
# Write your code below.

#<code to open the file>
#<code to read the file>
#<function call to generate_cloud()>
trump_file = open('Trump.txt', 'r')
trump_text = trump_file.read()
generate_cloud(trump_text, 'trump_cloud.png')
# You now successfully created word clouds from text files. 

