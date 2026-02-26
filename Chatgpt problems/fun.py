# 1) Write a function that prints “Hello World”.
def print_hello():
    print("Hello world")
    
print_hello()

# 2) Write a function that takes a number and returns its square.
def square_num(n):
    num = n * n
    print("Sqaure of number:",num)
    return num

square_num(12)

# 3) Write a function that takes two numbers and returns their sum.

def sum_num(a, b):
    sum = a + b
    print("Sum of two numbers:",sum)
    return sum

sum_num(2, 3)

# 4) Write a function that takes a number and checks whether it is even or odd.
def odd_even(num):
    if (num % 2 == 0):
        print("Even")
    else:
        print("Odd")
    
odd_even(3)

# 5) Write a function that takes a name as input and prints a greeting message.
def greet_mes(name):
    print("Welcome to python",name)

greet_mes("Khushi")

# 6) Write a function that takes a number and returns factorial of that number.
def fact_num(nums):
    fact = 1
    for i in range(1, nums + 1):
        fact *= i
        
    print("factorial of number =", fact)
    
fact_num(5)

# 7) Write a function that takes two numbers and returns the larger number.
def largest_num(num1, num2):
    if(num1 > num2):
        print("Num1 is largest",num1)
    else:
        print("Num2 is largest",num2)
        
largest_num(101, 201)

# 8) Write a function that takes a number and prints numbers from 1 to that number.
def print_num(num):
    for i in range(1, num + 1):
        print(i)
        
print_num(6)

# 9) Write a function that takes a string and returns its length.
def string_len(val):
    print("Length of the string:",len(val))
    return val    
string_len("KhushiPujari")

# 10) Write a function that takes a number and checks if it is positive, negative, or zero.
def pos_neg(number):
    if (number > 0):
        print("Positive number", number)
    elif (number < 0):
        print("Negative number", number)
    else:
        print("Zero")
        
    return number

pos_neg(-5)


# 11) Write a function that returns the cube of a number.
def cube_num(i):
    cube = i * i * i
    print("Cube of the number:",cube)
    return cube

cube_num(5)

# 12) Write a function that takes a number and prints whether it is divisible by 5 or not.
def divisible_num(j):
    if(j % 5 == 0):
        print("Divisible by 5:",j)
    else:
        print("Not divisible by 5:",j)
        
    return j

divisible_num(4)

# 13) Write a function that takes three numbers and returns the smallest one.
def three_num(a, b, c):
    if(a < b and a < c):
        print("A is smallest")
    elif (b < c):
        print("B is smallest")
    else:
        print("C is smallest")
        
three_num(-3, -2, -1)

# 14) Write a function that takes a number and counts how many digits it has.
def count_num(k):
    count = 0
    while k > 0:
        count += 1
        k //= 10
    
    print("Count of num:", count)
    return count

count_num(12345678910112)

# 15)Write a function that takes a string and prints each character on a new line.
def string_val(string):
    for item in string:
        print(item)
    
    return item

string_val("Khushi")

# 16) Write a function that takes a number and returns True if it is a palindrome, otherwise False.
def palin_num(numbers):
    original = numbers
    reverse = 0
    
    while numbers> 0:
        palin = numbers % 10
        reverse = reverse * 10 + palin
        numbers = numbers // 10
        
    if (original == reverse):
        print("Number is Palindrome")
    else:
        print("Number is not Paliindrome")
        
palin_num(121)

# 17) Write a function that takes a number and prints all even numbers from 1 to that number.

def even_num(n1):
    for i in range(1, n1 + 1):
        if ( i % 2 == 0):
            print(i)
            
even_num(100)

# 18) Write a function that takes a list and returns the largest element.
def largest_num(list):
    largest = list[0]
    
    for i in list:
        if (i > largest):
            largest = i
    
    print("Largest number :", largest)
    return largest

largest_num([11, 55, 33 ,44])


# 19) Write a function that takes a list and returns the sum of all elements.

def sum_elements(n1):
    sum = 0
    for i in n1:
        sum += i
        
    print("sum of all elemnts :", sum)
    return sum

sum_elements([1,2,3,4])

#  20) Write a function that takes a list and prints all elements.
def print_list(list1):
    for i in list1:
        print(i)
    
print_list([1,2,3])

# 21) Write a function that takes a list and returns the length of the list (don’t use len()).
def len_list(list2):
    length = list2[0]
    count = 0
    for i in list2:
        count += 1
        
    print("Length of list is:",count)
    return count

len_list([1,2,3,4])

# 22) Write a function that takes a list and returns the smallest element.
def small_num(list3):
    small = list3[0]

    for i in list3:
        if( i < small):
            small = i
    
    print("Smallest number", small)
    return small_num

small_num([1, 2, 3, 0, -1, -4, -6])        

# 23) Write a function that takes a list and checks if an element exists in the list.
def element_name(list4):
    element = "pujari"
    # i = list4[0]
    for i in list4:
        if (element in i):
            print("Found")
            break
        else:
            print("It does not exist", element)
            break
    # return element

element_name(["Khushi", "Maggie"])

# 25) Write a function that takes a list and returns the second largest number.
def sec_large_num(list5):
    large = 0
    sec_large = 0
    for i in list5:
        if(i > large):
            sec_large = large
            large = i
            
    print("Second largest number:",sec_large)
sec_large_num([1, 2, 3, 7])
        
# 26) Write a function greet(name) that prints:
 # Hello, <name>! Welcome to Python.
 
def greet(name):
    print(f"Hello, {name}! Welcome to Python")
    
greet("Khushi")
