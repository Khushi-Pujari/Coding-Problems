#while loop

#1) Print numbers from 1 to 10
i = 1
while i <= 10:
    print(i)
    i += 1
    
#2) Print numbers from 10 to 1
a = 10
while a >= 1:
    print(a)
    a -= 1
    
# 3) Print even numbers between 1 to 20
num = 1
while num <= 20:
    if(num % 2 == 0):
        print("Even numbers:-", num)
    num += 1
    
#4) Print odd numbers from 1 to 20
num1 = 1
while num1 <= 20:
    if(num1 % 2 != 0 ):
        print("Odd numbers:-", num1)
    
    num1 +=1
    
#5) Print multiplication table of 2
n = 2
i = 1

while i <= 10:
    print(n * i)
    i += 1
    
#6) Print numbers until the number becomes greater than 10. 
number = 1
while number <= 10:
    print(number)
    number += 1

#7) print sum of num 1 to 10
n = 1
sum = 0

while n <= 10:
    sum += n
    n += 1
    
print("Total sum:", sum)

#8) Print digits of a number (example: 123 → 1 2 3).
num8 = 123
last = 0
rev_new = 0
last_val = 0
while(num8 > 0):
    last = num8 % 10
    rev_new = rev_new * 10 + last
    num8 //= 10
    
while(rev_new > 0):
    last_val = rev_new % 10
    rev_new //= 10

    print(last_val)
    
#9) reverse a number
num9= int(input("Enter number:"))
sec_num = num9
rev = 0
while(sec_num > 0):
    last_digit = sec_num % 10
    rev = rev * 10 + last_digit
    sec_num = sec_num // 10

print("Reverse number:",rev)

#10) count digit in a number
num10 = int(input("Enter a number:"))
count = 0
while num10 > 0:
    num10 = num10 // 10
    count += 1
    
print("Count of digit in a number",count)

# 11)Check whether a number is a palindrome or not.
num11 = 121
sec_val = num11
palin = 0
rev_num = 0
while (sec_val > 0):
    last_num = sec_val % 10
    rev_num = rev_num * 10 + last_num
    sec_val = sec_val // 10

if (num11 == rev_num):
    print("Its a palindrome")
else:
    print("not a palindrome")

# 12) Find the sum of digits of a number.
num12 = 1234
sum = 0
while num12 > 0:
    digit_last = num12 % 10
    sum += digit_last
    num12 //= 10
print(sum)

# 13) Print all factors of a number.
num13 = 24
sec_var = 1
while sec_var <= num13:
    if( num13 % sec_var == 0):
        print(sec_var)
    sec_var += 1
    
# 14) Find the factorial of a number using while loop.
num14 = 5
fact = 1
while num14 > 0:
    fact = fact * num14
    num14 -= 1
    
print(fact)

# 15) Find armstrong number or not
num15 = 153
sec_num = num15
new_num = 0
sum = 0
while sec_num > 0:
    digit = sec_num % 10
    new_num = digit ** 4
    sum += new_num
    sec_num = sec_num // 10
    
if num15 == sum:
    print("Its a armstrong number")
else:
    print("Its not a armstrong number")

# 16)Find the largest digit in a number.
num16 = 154
largest = 0
while num16 > 0:
    sec_digit = num16 % 10
    if sec_digit > largest:
        largest = sec_digit
    num16 //= 10
    
print(largest)

# 17)Print the ASCII value of characters from A to Z.
num17 = 65
while num17 <= 90:
    print(num17, chr(num17))
    num17 += 1
    
