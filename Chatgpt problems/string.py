#1) Take a string and print its length.
name = "Khushi"
print(len(name))

# 2) Print the first and last character of a string.
n = "Khushi"
print(n[0], n[-1])

#3) Convert a string to uppercase and lowercase
val = "hello WORLD"
print(val.upper()) # upper
print(val.lower()) # lower

#4) Check whether a string is empty or not.
n1 = "Hello World"
val1 = len(n1)
if(val1 == 0):
    print("String is empty")
else:
    print("string is not empty")
    
#5) Count how many spaces are in a string.
n2 = "Hello world"
print(n2.count(" "))

#6) Count how many vowels are in a string.
n3 = "Hello World AEIOU"
char = "aeiouAEIOU"
count = 0
for i in n3.lower():
    if(i in char):
        count+= 1
        
print("Number of vowels are in a string:",count)

# 7) Replace all spaces with -.
n4 = "Name Khushi"
print(n4.replace(" ", "-"))

#8) Count how many times a character appears in a string.
n5 = "khushiii"
count = 0
for i in n5:
    if( i == "i"):
     count += 1

print("Number of times a character appears in a string:",count)

#9) Check if a string contains a specific word.
n6 = "Hello World Khushi"
word = "Khushi"
if (word in n6):
    print("YES")
else:
    print("NO")
    
# 10) Print each character of a string on a new line.
n7 = "Python Programming"
for i in n7:
    print(i)
    
    
# 11) Remove all spaces from a string.
n8 = " Hello World Khushi Pujari"
print(n8.replace(" ", ""))


# 12) Reverse a string.
n9 = "hello world"
print(n9[::-1])

# 13) Check if a string is a palindrome (e.g., madam).
n10 = "nitin"
palin = n10[::-1]
if n10 == palin:
        print("Its a palindrome")
else:
        print("Its not a palindrome")
        
# 14) Capitalize the first letter of each word.
n11 = "hello world khushi pujari"
print(n11.title())

