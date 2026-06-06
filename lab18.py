#Write a program to check if a string is a palindrome (reads the same forwards and backwards).
string=input("Enter the value or a string:")
reverse=""
for char in string:
 reverse=char+reverse
if string==reverse:
  print("The given string is palindrome. ")
else:
 print("The given number is not palindrome.")
