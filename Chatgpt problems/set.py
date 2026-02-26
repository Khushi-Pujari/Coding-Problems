# set problem

# 1) Create a set of 5 numbers and print it.
set1 = {1, 2, 3, 4, 5}
print(set1)

# 2) Add 40 to the set.
set2 = {10, 20, 30}
set2.add(40)
print(set2)

# 3) Remove 3 from the set.
set3 = {1, 2, 3, 4, 5}
set3.remove(3)
print(set3)

# 4) Write a program to check whether 25 exists in:
set4 = {10, 20, 30 ,40}
num = 25
if num in set4:
    print("Exists")
else:
    print("Doesn't exists")
    
# 5) Print the number of elements 
set5 = {10, 20, 30, 40, 50}
print(len(set5))

# 6) Find the union of two sets
set6a = {1, 2, 3}
set6b = {2, 3, 4}

union_element = set6a.union(set6b)
print(union_element)

# 7)Find the intersection of two sets
set7a = {11, 22, 33, 55}
set7b = (33, 44, 55)

inter_sets = set7a.intersection(set7b)
print(inter_sets)

# 8) Find the difference between two sets
set8a = {10, 20, 30, 40}
set8b = {30, 40, 50, 60}

diff_set = set8a.difference(set8b)
print(diff_set)

# 9) Convert this list into a set to remove duplicates
list1 = [1, 2, 2, 3, 4, 4, 5, 5]

set9 =set(list1)
print(set9)

#10)Convert the string "mississippi" into a set and print it.
str = "mississippi"
set10 = set(str)
print(set10)

# 11) Take two lists from user and print common elements using sets.
lst = []
lst1 = []

n1 = int(input("How many numbers:"))
for i in range(n1):
    num1 = int(input("Enter number:"))
    lst.append(num1)

print(lst)

n2 = int(input("How many numbers:"))
for i in range(n2):
    num2 = int(input("Enter number:"))
    lst1.append(num2)
    
print(lst1)

set11a = set(lst)
set11b = set(lst1)

common_elem = set11a.intersection(set11b)
print(common_elem)

# 12)Check whether {1, 2} is a subset of {1, 2, 3, 4}
set12 = {1, 2, 3, 4, 5}
sub_set = {1, 2}
subset = sub_set.issubset(set12)
print(subset)

# 13)Count how many unique words are in a user-input sentence.
str1 = input("Enter sentence:")
set13 = set(str1)
print(set13)