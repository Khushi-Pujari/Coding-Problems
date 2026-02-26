# dictionary problem

#1) Create a dictionary with 5 key–value pairs and print all keys, values, and items.
dict1 = {
    "Name" : "Khushi",
    "Location": "Pune",
    "Phone-no": "9876543210",
    "Gender" : "Female",
    "Email" : "khushi@gmail.com"
}

print(dict1.keys())                                 # keys
print(dict1.values())                               # values
print(dict1.items())                                # items
# pairs = list(dict1.items())
# print(pairs[0])

# 2) Given a dictionary, print the sum of all values.
dict2 = {
    'a' : 10,
    'b' : 20,
    'c' : 30
}
sum = 0
for i in dict2.values():
    sum += i
    
print("Sum of all values",sum)

# 3) Check whether a key exists in a dictionary or not.
dict3 = {
    "Math" : 88,
    "Python" : 99
}
key = "CPP"
if key in dict3:
        print("Its exsists")
else:
        print("Doesn't exists")
    
# 4)Count the number of keys in a dictionary without using len().
dict4 = {
    "name" : "khushi",
    "dob" : 29/12/2004,
    "email" : "khushi@gmail.com",
    "gender" : "female",
    "location" : "Pune"
}
count = 0
for i in dict4.keys():
    count += 1

print("The number of keys in a dictionary are:",count)

# 5) Convert two lists into a dictionary.
keys = ['name', 'age', 'city']
values = ['Khushi', 20, 'Pune']

merge = dict(zip(keys, values))
print(merge)

# 6)Write a program to merge two dictionaries.
dict6 = {'a' : 1, 'b' : 2}
dict_6 = {'c' : 3, 'd' : 4}

dict6.update(dict_6)
print(dict6)

# 7) Find the key with the maximum value in a dictionary.
dict7 = {'x': 25, 'y': 40, 'z': 10}
first = 'x'
for i in dict7:
    if dict7[i] > dict7[first]:
        first = i
        
print("The key with the maximum value in a dictionary:",first)

# 8) Remove a key from a dictionary only if it exists.
dict8= {
    'a' : 89,
    'b' : 90,
    'c' : 96
}
key1 = 'c'

if key1 in dict8:
    dict8.pop(key1)
    
print(dict8)

# 9)Print all keys whose values are even.
dict9 = {
    'A' : 1,
    'B' : 2,
    'C' : 3
}
val = 'A'
for i in dict9:
     if dict9[i] % 2 == 0:
        val = i

print(val)