#Write a function that counts vowels and consonants in a string.
def vow_and_cons(string):
    vowels=0
    consonants=0
    for char in string:
      if char in "aeiouAEIOU":
        vowels+=1
      elif char.isalpha():
        consonants+=1
    return vowels,consonants
      

string =input("Enter the string:")
v,c=vow_and_cons(string)
print("Vowels:",v)
print("Consonants:",c)