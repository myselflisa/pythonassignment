#Write a program that converts numerical marks to letter grades:
#90-100: A 80-89: B 70-79: C 60-69: D Below 60: F

marks=int(input("Enter the marks  :"))
if marks<=100 and marks>=90:
    print("The letter grade is A.")
elif marks<=89 and marks>=80:
    print("The letter grade is B.")
elif marks <=70 and marks >=79:
    print("The letter grade is C")
elif marks<=60 and marks >=69:
    print("The letter grade is D")
else:
    print("The letter grade is F")
