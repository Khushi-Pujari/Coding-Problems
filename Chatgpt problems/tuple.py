# 1) Create a tuple of 5 numbers and print it.
tup1 = (1, 2, 3, 4, 5)
print(tup1)

# 2) Access the first and last element of a tuple.
tup2 = ("red", "blue", "black", "white")
print(tup2[0], tup2[-1])

# 3) Find the length of a tuple.
tup3 = ("orange", 3 , "white", "apple", -1)
print(len(tup3))

# 4)Check whether an element exists in a tuple.
tup4 = ("Khushi", "Pujari", "Python")
element = "Html"
if element in tup4:
    print("It Exists")
else:
    print("It doesn't exists")
    
# 5) Print all elements of a tuple using a loop.
tup5 = ("bike", "car", "scooter", "bus", "train")
for i in tup5:
    print(i)
    
# 6) Find the maximum and minimum element in a tuple.
tup6 = (1, 2, 3, 4, 5, 9, -1)
max = tup6[0]
min = tup6[0]
for i in tup6:
    if i >= max:
        max = i
        
    if i < min:
        min = i
        
print("Maximum element in a tuple:",max)
print("Minimum element in a tuple:",min)

# 7) Count how many times an element appears in a tuple.
tup7 = (1, 2, 3, 4, 5, 6, 6)
print(tup7.count(6))

# 8) Convert a tuple into a list.
tup8 = ("red", "white", "blue", "green", "black")
new_list = list(tup8)
print(new_list)

# 9)Convert a list into a tuple.
list1 = [1, 2, 3, 4, 5, 6]
new_tup = tuple(list1)
print(new_tup)

# 10)Reverse a tuple.
tup10 = (1, 2, 3, 4, 5)
print(tup10[::-1])

# 11) Given a tuple of numbers, print only even numbers.
tup11 = (11, 22, 33, 44, 55)
for i in tup11:
    if i % 2 == 0:
        print("Even", i)
        
# 12) Find the sum of all elements in a tuple.
tup12 = (1, 2, 3, 4, 5)
sum = 0
for i in tup12:
    sum += i
    
print("The sum of all elements in a tuple:", sum)

# 13) Create a tuple and remove duplicate values (hint: type conversion).
tup13 = ("red", "white", "black", "blue", "purple", "white", "red")
new_list = list()
for i in tup13:
    if i not in new_list:
        new_list.append(i)
        
print(new_list)

# 14) Find the index of a given element in a tuple.
tup14 = ("red", "white", "black", "blue", "magenta", "brown" ,"olive")
num = "olive"
idx = -1
for i in range(len(tup14)):
    if tup14[i] == num:
        idx = i
        
print(idx)

# 15) Check if a tuple is empty or not.
tup15 = ()
if len(tup15) == 0:
    print("Empty")
else:
    print(tup15)
    
# 16)Given a tuple (1, 2, 3, 4), change it to (1, 2, 5, 4).
tup16 = (1, 2, 3, 4)
lst = list(tup16)
if lst[2] == 3:
    lst[2] = 5

tup = tuple(lst)
print(tup)

# 17) Create a tuple of tuples and print each inner tuple.
tup17 = ((1, 2),(2, 3), (3, 4))
for i in tup17:
    print(i)
    
# 18) Merge two tuples into one.
tupa = ("red", "blue")
tupb = ("black", "white")
print(tupa + tupb)

# 19) Unpack a tuple into different variables.
tup19 = ("red", "blue", "white")

a, b, c = tup19   # unpack
print(a)
print(b)
print(c)

# 20)Find the second largest element in a tuple.
tup20 = (11, 22, 44, 33, 55)
large = tup20[0]
second_large = tup20[0]

for i in tup20:
    if i > large:
        second_large = large
        large = i
        
# print(large)
print(second_large)

# lst1 = list(tup20)
# lst1.sort()

# print(lst1[-1])

# 21) Create a tuple with 6 elements and print only elements at even indexes.
tup21 = ("red", "blue", "black", "white", "green", "pink")
print(tup21[::2])

# 22)Count how many odd numbers are present in a tuple.
tup22 = (1, 9, 3, 7, 5, 11)
count = 0
for i in tup22:
    if i % 2 != 0:
        count += 1
        
print("ODD Count:", count)

# 23) Print the tuple in reverse order.
tup23 = ("a", "b", "c", "d", "e")
print(tup23[::-1])

# 24) Find the index of a given element without using index().
tup24 = ("A", "B", "C", "D", "E")
element = "C"
idx = -1
for i in range(len(tup24)):
    if tup24[i] == element:
        idx = i
        
print(idx)

# 25)Swap the first and last element of a tuple.
tup25 = (1, 2, 3, 4, 5, 6)
lisst = list(tup25)

third_val = lisst[0]
lisst[0] = lisst[-1]
lisst[-1] = third_val

new_tuple = tuple(lisst)
print(new_tuple)

# 26) Given a tuple of numbers, create a new tuple with only numbers greater than 10.
tup26 = (1, 5, 10, 15, 20, 25, 60)
list2 = list()
for i in tup26:
    if i > 10:
        list2.append(i)
        
new_tup1 = tuple(list2)
print(new_tup1)
 

# 27) Check whether a tuple is a palindrome.
tup27 = (1, 2, 1, 3)
palin = tup27[::-1]
if tup27 == palin:
    print("Its a palin")
else:
    print("not a palin")

# 28) Sort a tuple without using sort() directly on tuple.

