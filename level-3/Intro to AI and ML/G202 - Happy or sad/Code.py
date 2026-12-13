# Program ID: G202
# Exercise Type: Happy or sad
# Project Components:
# - Review the sentiment classification task
# - Define labeled training sentences and test examples
# - Convert text into count vectors
# - Fit a decision tree and predict labels
# - Provide a function for classifying another sentence

# Original code starts below

'''Before the tasks'''

# What is Classification?
# What do we need to train a machine learning model?
# What happens in the training phase of an ML program?

'''Task 1:  Introduction to Sentiment Analysis'''

# Have you ever been to the zoo? Do you like going there? Why?
# Let’s say Barry and Harry are two brothers and their parents are taking them to the zoo.
# Harry likes going to the zoo, but Barry doesn’t. 
# What is the conversation that Harry and Barry might have?
# Write at least three sentences that both the brother’s might say about going to the zoo. 
  # Harry (likes zoos):
  # Barry (doesn’t like zoos):  

# Between Barry and Harry whose sentences are generally positive?
# How do you know that?
# Can a computer identify positive and negative sentences?
# We can do that with the help of an application of machine learning called sentiment analysis. 
# Sentiment analysis is an ML technique which can be used to determine whether a text is positive or negative. 
# We will use the Scikit-learn module to implement sentiment analysis in Python.
# Scikit is an open-source machine learning library.
# Uncomment the line below to import the required classes from Scikit-learn. 

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.tree import DecisionTreeClassifier

# We will learn more about these classes in the following tasks. 

'''Task 2: Preparing data'''

# We need data and labels to train our ML model.
# What kind of data have we used before in our ML models?
# What can we use as data in Sentiment Analysis?
# You’re right! As we are working with text, our data will be a string of characters. 
# What labels will we need to give to our data?
# Now that we know something about our data and labels, let’s start preparing them.
# We will create two lists to store the data for the two labels. 
# Uncomment the code given below and explain what it does.

negative_texts = [ "we hate you", "they hate us", "you are bad", "he is bad", "we hate mary" ] 
positive_texts = [ "we love you", "they love us", "you are good", "he is good", "they love mary" ]

# To create a robust ML model, we need a variety of  positive and negative sentences.
# Add more positive and negative sentences to the lists.

# These two lists combined give us the data that we will use to train our model.
# Let us concatenate the two lists to create our training dataset.

training_texts = negative_texts + positive_texts

# Now that we have created the training dataset, we need to create labels for it. 
# What are the labels given to the data?
# To label the data we will create a list called training_labels such that: 
  # The list is made of labels “positive” and “negative”.
  # Each element in the training_texts lists corresponds to the element at the same location in the training_labels list. 
# As an example, take a look at the image given below. 

# As we have combined negative first and then positive, we will create a list of the labels as follows:

training_labels = ["negative"] * len(negative_texts) + ["positive"] * len(positive_texts)


# But how will we know if our model is performing well?
# You’re right! But to test our model, we will need more data. 
# The testing data needs to have both positive and negative text. 
# Let’s create a new list of texts which can be used to test our model. 
# Uncomment the code given below and add a few sentences in the list. 

test_texts = [ "they love mary", "they are good", "why do you hate mary", "they are almost always good", "i love pizza" ] 
# We have now prepared our data. 

'''Task 3: Vectorization'''

# We have collected data and labels. 
# What do we do next in an ML project?
# You’re right! Now we need to train our model. 
# Earlier you identified positive and negative sentences with the help of words like: 
  # Love
  # Hate
  # Bad
  # Like
  # Enjoy, etc. 
# But a computer cannot understand the meaning of these words. 
# Therefore we need to transform our data into a form that can be understood by a computer. 
# For that, we will convert each of our sentences into a vector or a list of numbers. 
# This process is called vectorization. 
# Here are the steps to vectorize our data, 
  # Find out the unique words in our data. 
  # Order the unique words. 
  # Count the number of times each unique word appears in each string. 
  # Create vectors for each string. 
# Let us take an example:
# ["nice pizza is nice", "what is pizza", “what is nice pizza”]  
# How many sentences are there in the list given above?
# How many unique words are there in those three sentences?
# Great! Now we need to decide an order for the unique words. 
# In this case, let’s take the order: 
  # nice
  # pizza
  # is
  # what
# How many times do these words appear in the sentence “nice pizza is nice”?
  # nice: 
  # pizza: 
  # is: 
  # what: 
# We can use this information and create the vector [2, 1, 1, 0] for the given sentence. 

# Take a look at the image given below to understand the process better. 

# Similarly, can you find the vector for the sentence “what is nice pizza”? 
  # nice: 
  # pizza: 
  # is: 
  # what: 

# Vector: 

# Scikit-learn performs these actions with the help of two functions: fit and transform. 
# First we need to create an instance of CountVectorizer()

vectorizer = CountVectorizer()

# Then we will use the fit() function to find and order the unique words in our training dataset. 

vectorizer.fit(training_texts)

# Then we can use the transform function to create vectors for our training dataset. 

training_vectors = vectorizer.transform(training_texts) 

# Replace the placeholder below to create the vectors for the test dataset. 

testing_vectors = vectorizer.transform(test_texts)

# We have now converted our data into a form that can be understood by a computer. 

'''Task 4:  Classify'''

# We have now converted our data and labels into a format that the computer can understand. 
# Now we can use them to train an ML model. 
# After we have trained our model, we can classify any string after vectorizing it. 
# The ML model we use is called a Decision tree classifier. 
# A decision tree is a flow chart, which looks like a tree.
# Every node in the tree is a test and every leaf is a label. 
# For example, look at this image. 

# In the image we have an example of a decision tree classifier: 
  # At the first node, we ask: is the animal a dog or a cat? 
  # At the second node, we ask: is the animal black or white? 
  # Based on these questions we can assign one of the four labels to the animal. 
# To implement this with our data we will use tree.DecisionTreeClassifier()
# We first have to create an instance of the classifier. 

classifier = DecisionTreeClassifier() 

# Then we fit in the training_vector and labels and predict the testing.

classifier.fit(training_vectors, training_labels) 

# Now that we have trained our model, we can use it to test our testing data. 

predictions = classifier.predict(testing_vectors) 
print(predictions)

# How many of the predictions are correct?

'''Task 5: Writing a function'''

# We have now trained our ML model. 
# The input and the output of the predict() function of the model are in the form of a list. 
# We want to access our model from a different file. 
# For that, we want a function which can 
  # take a single string as an input 
  # and give its label as an output. 
# Create a function called sentiment_classification() in main.py. 

def sentiment_classification(text):

# What is the input in the transform function?
# To make a list out of a single string, we just need to add square brackets around it. 
# Uncomment and complete the code given below. 
  
  text_vector = vectorizer.transform(text)
  prediction = classifier.predict(text_vector)
  return prediction[0]

# Now we have written a function which we can import to a different file. 