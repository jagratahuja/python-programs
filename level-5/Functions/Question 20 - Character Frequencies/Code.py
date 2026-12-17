# Program ID: Question 20
# Exercise Type: Character Frequencies
# Tasks Included:
# - Task 1: Build and display a frequency dictionary for the characters in a string

# Original code starts below

# Program using a function to count and display the frequency of each character in a string

def char_frequency(s):
    freq = {}
    for ch in s:
        if ch in freq:
            freq[ch] = freq[ch] + 1
        else:
            freq[ch] = 1
    return freq

string = input("Enter a string: ")
result = char_frequency(string)

print("\nCharacter frequencies:")
for ch in result:
    print("'" + ch + "'", ":", result[ch])
