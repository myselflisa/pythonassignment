#Write a function that calculates the sum of all numbers from 1 to n using a loop.
def sum_n(n):
   sum=0
   for i in range(1,n+1):
     sum+=i
   return sum
n=int(input("Enter the value of n:"))
print(sum_n(n))
