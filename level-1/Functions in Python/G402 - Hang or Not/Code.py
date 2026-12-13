# Program ID: G402
# Exercise Type: Hang or Not
# Project Components:
# - Prepare a word, clues and stick-figure drawings, then supply helpers for updating the clues

# Original code starts below

import random
def getclues():
  clues=["?","?","?","?","?"]
  return clues

def getword():
  category=input("Which Category word you'll like to guess\nPress 1 for fruit\nPress 2 for animals\nPress 3 for body parts and organs")
  if category=="1":
    words=["apple","berry","guava","melon","mango","peach","grape"]
  elif category=="2":
    words=["mouse","zebra","sheep","tiger","horse","hyena","camel"]
  elif category=="3":
    words=["lungs","liver","heart","gland","chest"]
  else:
    words=["lungs","liver","heart","zebra","sheep","tiger","berry","guava"]

  secret_word=random.choice(words)
  return secret_word

def getstickmen(x):
  stickmen = [
"\
|------\n\
|    O\n\
| ---|---\n\
|   / \\ \n\
|  /   \\ \n\
|_____",

"\
|------\n\
|    O \n\
| ---|---\n\
|\n\
|\n\
|_____",

"\
|------\n\
|    O\n\
|\n\
|\n\
|\n\
|_____",

"\
|------\n\
|\n\
|\n\
|\n\
|\n\
|_____",

"\
|\n\
|\n\
|\n\
|\n\
|_____",

"\n\n\n\n______",

"\n\n\n\n\n",
] 
  return stickmen[x] 
  
def update_clue(guessed_letter,secret_word,clues):
  index=0
  while index<len(secret_word):
    if guessed_letter==secret_word[index]:  
      clues[index]=guessed_letter
    index=index+1  

def check_clues_left(clues):
  ct=0
  while ct<len(clues):
    if clues.count("?")!=0:
      return True
    else:
      return False  




