#Write a program to count the number of vowels in a string.
name=input("Enter the vowel:")
count=0
vowels="aeiouAEIOU"
for char in name:
    if char in vowels:
        count+=1
print("Number of vowels:",count)