#Write a program to check if a person is eligible to vote. Also check if they are a senior citizen (age >= 60).
age=int(input("Enter the age of the person:"))

if age>=18 and age>=60:
    print("The person is eligible to vote and they are a senior citizen.")
elif age>=18 and age<60:
    print("The person is eligible to vote and they are not a senior citizen.")
else:
    print("The person is not eligible to vote and they are not a senior citizen.")