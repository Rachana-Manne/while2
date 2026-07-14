# Print all numbers from 1 to 100 using a while loop
a=1
while a<=100:
    print(a)
    a+=1
#   Simulate a fan regulator by printing the numbers from 1 to 5 and then back to 1 using a while loop
import time
a=1
while a<=5:
    time.sleep(1)
    print(a)
    a+=1
b=4
while b>=1:
    time.sleep(1)
    print(b)
    b-=1  
# Print all even numbers from 1 to 100 using a while loop
def print_even_numbers():
    i = 2
    while i <= 100:
        print(i)
        i += 2

print_even_numbers()
# Print all odd numbers from 1 to 100 using a while loop
def print_odd_numbers():
    i = 1
    while i <= 100:
        print(i)
        i += 2

print_odd_numbers()
# Write a program to find the sum of numbers from 1 to n (where n is a user-inputted number) using a while loop
n=int(input("enter a number:"))
a=1
sum1=0
while a<=n:
    sum1+=a
    a+=1
print(sum1)
# Calculate the factorial of a given number using a while loop
n=int(input("Enter a number: "))
if n < 0:
    print("Factorial not defined for negative numbers")
else:
    fact=1
    while n>1:
        fact=fact*n
        n-=1
    print(fact)
#    Reverse a given number using a while loop
n=123
rev=0
while n>0:
    digit=n%10
    n=n//10
    rev=rev*10+digit
print(rev)
# Check whether a given number is a palindrome or not using a while loop
n=121
t=n
rev=0
while n>0:
    digit=n%10
    n=n//10
    rev=rev*10+digit
if t==rev:
    print("palindrome")
else:
    print("not palindrome")
# Count the number of digits in a given number using a while loop
n=int(input("Enter a number: "))
count=0
if n == 0:
    count = 1
else:
    while n>0:
        digit=n%10
        n=n//10
        count+=1
print(count)
# Find the sum of the digits of a given number in Python using a while loop
n=1234
sum1=0
while n>0:
    digit=n%10
    n=n//10
    sum1+=digit
print(sum1)