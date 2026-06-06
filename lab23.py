#Write a function to check if a year is a leap year.
def is_leap_year(year):
    if(year%400==0) or (year%4==0 and year%100!=0):
        return True
    else:
        return False
year=int(input("Enter the year:"))
print(is_leap_year(year))