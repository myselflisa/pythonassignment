#Create a function that converts marks to grades using if-elif-else.
def marks_to_func(marks):
    if marks<=100 and marks>=90:
        return "A"
    elif marks<=89 and marks>=70:
        return "B"
    elif marks<=69 and marks>=50:
        return "C"
    else:
        return "D"
marks=int(input("Enter the marks in number:"))
print("Grade:",marks_to_func(marks))


