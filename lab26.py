#Write a function to reverse a string using a loop.
def rev_string(string):
    reverse=""
    for char in string:
      reverse=char+reverse
    return reverse

string=input("Enter the string:")
print("Reversed string is:",rev_string(string))