#Write a function that takes a number and returns whether it's even or odd.

def even_odd(num):
    if num%2==0:
       return "Even"
    else:
        return "Odd"

number=int(input("Enter the number :"))
print(even_odd(number))
