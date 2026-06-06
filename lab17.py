#Write a program to reverse a string using a for loop.

string=input("ENter the value or a string:")
reverse=" "
for char in string:
  reverse=char+reverse
print(reverse)