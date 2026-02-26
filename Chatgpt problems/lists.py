# 1) Create a list of 5 numbers and print it.
l1 = [1, 2, 3, 4, 5]
print(l1)

# 2) Find the length of a list.
l2 = [11, 22, 33, 44, 55, 66]
print(len(l2))

# 3) Access the first and last element of a list.
l3 = [11, 22, 33, 44, 55]
print("First number:",l3[0] , "Last number:", l3[-1])

#4) Add an element to the end of a list.
l4 = ["apple", "kiwi", "watermelon", "banana"]
l4.append("strawberry")
print(l4)

# 5) Remove a specific element from a list.
l5 = ["red", "orange", "black", "white", "pink"]
l5.pop(4)
print(l5)

# 6) Check if an element exists in a list.
l6 = ["car", "bike", "auto", "train", "bus", "aeroplane"]
word = "cars"
if (word in l6):
    print("Exists")
else:
    print("Doesn't exists")
    
# 7) Print all elements of a list using a for loop.
l7 = ["Red", "Orange", "Watermelon", "Pineapple", "Papaya"]
for i in l7:
    print(i)
    
# 8) Find the sum of all elements in a list.
l8 = [1, 2, 3, 4, 5, 6, 7, 8]
sum = 0
for i in l8:
    sum +=i
    i += 1
    
print(sum)

# 9) Find the maximum and minimum element in a list.
l9 = [10, 20, 30, 40 ,50]
print(max(l9))
print(min(l9))

# 10)Reverse a list.
l10 = ["red", "white", "black", "pink"]
rev =[]

for i in l10:
    rev= [i] + rev

print(rev)
# 11) Count how many times an element appears in a list.
l11 = [1, 2, 3, 4, 5, 1,1]
count = 0 
for i in l11:
    if i == 1:
        count += 1
        
# print(count)
print(l11.count(1))

# 12) Remove all duplicates from a list.
l12 = [1, 2, 3, 4, 5, 1, 2]
duplicate_number = []

for i in l12:
    if i not in duplicate_number:
        duplicate_number.append(i)
    
print(duplicate_number)

# 13) Sort a list in ascending order.
l13 = [55, 44, 33, 22, 11]
l13.sort()
print(l13)

# 14) Sort a list in descending order.
l14 = [10, 20, 30, 40, 50]
l14.sort(reverse=True)
print(l14)

# # 15) Find the second largest number in a list.
l15 = [11, 22, 33, 44, 55, 66, 77]
largest = l15[0]
second_large = l15[0]
for i in l15:
    if(i > largest):
        second_large = largest
        largest = i
       
print("Second largest number:",second_large)

        
# 16) Merge two lists into one.
a = [1, 2, 3]
b = [4, 5] 
print(a + b)   

# 17) Find common elements between two lists.
a1 = [1, 2, 3, 4, 5]
b1 = [2, 3, 4, 5, 6]
common = []

for i in a1:
    if i in b1:
        common.append(i)
        
print("Common number:", common)
# 18 Separate even and odd numbers from a list.
n18 = [1, 2, 3, 4, 5, 6]
for i in n18:
    if(i % 2 == 0):
        print("Even")
    else:
        print("Odd")
        
# 19) Create a new list containing squares of elements.
n19 = [2, 3, 4, 5]
new_list = []
for i in n19:
    new_list = n19[0] * n19[0]
    n19[0]+= 1
    
    print(new_list)
    
# 20) Copy one list into another.
l20 = [1, 2, 3, 4]
copy_list = l20.copy()
print(copy_list)

# 21) Create a list and print each element on a new line.
l21 = ["red", "blue", "black", "white"]
for i in l21:
    print(i)
    
# 22) Count how many elements are in a list.
l22 = [1, 2, 3, 4, 5,5]
count = 0

for i in l22:
    count+= 1
    
print(count)

# 23) Add 3 new elements to an existing list.
l23 = ["red", "white"]
# new1 = ["black", "blue", "pink"]
# add_new = l23 + new1
# print(add_new)
l23.extend([1, 2, 3]) 
print(l23)

# 24) Remove the last element from a list.
l24 = ["apple", "pineapple", "strawberry", "watermelon"]
l24.pop()
print(l24)

# 25) Check whether a number exists in a list.
l25 = [1, 2, 3, 4, 5, 6]
num = 6
for i in l25:
    if i == num:
        print("Exists")
            
            
# 26) Replace all negative numbers in a list with 0.
l26 = [1, 2, -1, -5, 8, 9, -9]

for i in range(len(l26)):
    if l26[i] < 0:
        l26[i] = 0

print(l26)
       
    
# 27) Find the average of numbers in a list.
l27 = [1, 2, 3, 4, 5, 6]
sum = 0

for i in l27:
    sum += i 
    avg = sum // len(l27)
    
print(sum)
print(avg)

# 28) Count how many elements are greater than a given number.
l28 = [1, 2, 3, 4, 5, 6, 50, 60, 40]
num = 10
count = 0
for i in l28:
    if i > num:
        count += 1
        
print("Number of elements are greater than a given number:",count)

# 29) Swap the first and last elements of a list.
l29 = [1, 2, 3, 4, 5, 7]
third_num = l29[0]
l29[0] = l29[-1]
l29[-1] = third_num
print(l29)

# 30) Find the difference between the largest and smallest element.
l30 = [76, 2, 3, 4, 5, 6, 17]
large = l30[0]
small = l30[0]
for i in l30:
    if i > large:
        large = i
        
    if i < small:
        small = i
            
diff = large - small
print(large)
print(small)
print(diff)

# 31) Print elements at even indexes only.
l31 = ["red", "white", "black", "blue", "green", "purple", "cyan"]
print(l31[::2])

# 32) Find the index of the last occurrence of a number in a list.
l32 = [1, 2, 3, 4, 4, 5, 6, 7, 8, 9]
num = 4
idx = -1

for i in range(len(l32)):
    if l32[i] == num:
        idx = i
        
print("Index of the last occurrence of a number in a list:", idx)

# 33) Remove all empty strings from a list.
l33 = ["apple" ,"", "apple", "", "", ""]
new_list = []

for i in l33:
    if i != "":
        new_list.append(i)
        
print(new_list)