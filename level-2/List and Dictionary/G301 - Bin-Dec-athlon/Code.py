# Program ID: G301
# Exercise Type: Bin-Dec-athlon
# Tasks Included:
# - Task 1: Review decimal-to-binary conversion
# - Task 2: Review binary-to-decimal conversion
# - Task 3: Convert a fixed decimal example to binary
# - Task 4: Convert a fixed binary string to a decimal value

# Original code starts below

# Mr.Byte is curious to know computer machine language.
# He has heard the term binary code, but knows nothing about it.
# Do you know what a binary code is? 
# Machine language consists of binary digits (ones and zeros). 
# Any instruction to the computer goes in the form of a binary code.

'''Task 1: Decimal to Binary'''
print("****** Task 1: *****")
print()
# Do you know how to convert a decimal number to binary? 
# The steps to convert a decimal number to binary is:
# - Divide the number by 2
# - Continue dividing the quotient by 2 until you get a quotient of zero. 
# - Then display the remainder list in the reverse order
# Convert the given decimal numbers to binary (on a paper):
# - 18
# - 26
# - 12

'''Task 2: Binary to Decimal'''
print("****** Task 2: *****")
print()
# How will you convert a binary number to decimal? 
# The decimal number is equal to the sum of binary digits times their power of 2 (2n)
# Convert the given binary numbers to decimal:
# 1011
# 11110

'''Task 3: Decimal to Binary Converter'''
print("****** Task 3: *****")
print()
# Write a program that converts a decimal number to binary. 
# Your program must:
# - Take three numbers from the user and store it in a list
# - The numbers then needs to be converted into binary and displayed 
# You need to write a function for the conversion
x=46
remainder=[]
while x>=1:
  remainder.append(x%2)
  x=x//2
while remainder!=[]:
  print(remainder[-1])
  remainder.pop(-1)
  

'''Task 4:  Binary to Decimal Converter'''
print("****** Task 4: *****")
print()
# Write a program that converts a binary number to decimal.
# Your program must 
# - Take a binary number.
# - Calculate the length of the binary number.
# - Use for loop to convert binary to a decimal number.
# You need to write a function for the conversion
bin="1001001"
length=len(bin)
tot=0
for i in range(length):
 tot=tot+(2**(length-i-1)*int(bin[i]))
print(tot)














'''Brilliant!! You have created a binary to decimal and vice versa converter. Way to go!!'''