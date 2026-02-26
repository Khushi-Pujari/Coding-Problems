# 1)Write a program to create a file and write your name in it.
with open("Practice.txt", "w")as f:
    f.write("Khushi Pujari")
    
# 2)Write a program to open a file and read its content.
with open("Practice.txt", "r")as f:
    data = f.read()
    print(data)
    
#3) Write a program to write multiple lines into a file.
with open("practice.txt", "w")as f:
    f.write("Hello world")
    f.write("\nI am leaning python")
    f.write("\nfrom ApnaCollege")
    
# 4) Write a program to append a line to an existing file.
with open("Practice.txt", "a")as f:
    f.write("\nI am leaning File I/O")
    
# 5)Write a program to count the number of lines in a file.
with open("Practice.txt", "r")as f:
    data = f.read()
    count = 0
    line = data.split("\n")
    for i in line:
        count += 1

    print("Number of lines", count)


#6) Write a program to count the number of words in a file.
with open("Practice.txt", "r")as f:
    data = f.read()
    count = 0
    words = data.split()
    for i in words:
        count += 1
        
    print(count)
    
# 7) Write a program to count the number of characters in a file.
with open("Practice.txt", "r")as f:
    data = f.read()
    count = 0
    for i in data:
        count += 1
        
    print(count)
    
#8) Write a program to read a file line by line.
with open("Practice.txt", "r")as f:
    data = f.readline()
    print(data)
    
    data1 = f.readline()
    print(data1)
    
    data2 = f.readline()
    print(data2)
    
    data3 = f.readline()
    print(data3)
    
# 9) Write a program to copy content from one file to another file.
with open("Practice.txt", "r")as f:
    data = f.read()
    
with open("Practice1.txt", "w")as f1:
    f1.write(data)
    
# 10) Write a program to check whether a file exists or not.
import os
if os.path.exists("Practice.txt"):
    print("File exists")
else:
    print("Does'nt exists")