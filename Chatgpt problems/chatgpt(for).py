# FOR LOOP
#1) Print numbers 1 to 10
for i in range(1, 11):
    print(i)
    
#2) Print numbers from 10 to 1
for val in range(10, 0, -1):
    print(val)
 
#3) Even number from 1 to 20
for num in range(1,21):
    if(num % 2 == 0):
        print("Even number:", num)

#4) Odd number from 1 to 20
for el in range(1, 21):
    if (el % 2 == 0):
        print("Even numbers=",el)
        
#5) Multiplication of 5
num = 5
a = 1
for a in range(1,11):
    print(num * a)
    
#6) Square of numbers from 1 to 5
for i in range(1, 11):
    print(i * i)
    i += 1
    
#7) Print numbers from 1 to n(N given by user)
n = int(input("Enter a no:"))
for i in range(1, n+1):
    print(i)
    
#8) Print the sum of numbers from 1 to 10
sum = 0
for i in range(1, 15):
    sum += i
    i += 1
    
print("Total sum:", sum)

#9) Print all the numbers between 1 to 50 that are divisible by 5
for i in range(1, 51):
    if (i % 5 == 0):
        print("Divisible by 5 =",i)
        
#10) Count how many numbers are there between 1 to 100
count = 0
for i in range(1, 101):
    count += 1
    
print("Total count=", count)

# 11) Find the factorial of a number
fact = 1
for i in range(1, 11):
    fact = i * fact
    print(fact)
    
# 12) Count even and odd numbers between 1 and N
num = int(input("Enter a number:"))
for i in range(1, num + 1):
    if i % 2 == 0:
        print("Even", i)
    else:
        print("Odd", i)
        
# 13) Find the sum of digits of a number
sum = 0
for i in range(1, 6):
    sum += i
print(sum)

# 14) Reverse a number using a for loop 
num1 = 122
a = num1
rev = 0

for i in str(a):
    last_digit = a % 10
    rev = rev * 10 + last_digit
    a = a // 10
    
print(rev)

# 15) Print all factors of a number.
num15 = 15
for i in range(1, num15 + 1):
    if(num15 % i == 0):
        print(i)
    # i += 1
    

