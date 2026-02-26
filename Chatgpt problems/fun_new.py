# 1)Write a function that:
# Takes a list of numbers
# Returns a dictionary
# Keys → numbers
# Values → square of that number
def lst_dict(lst):
    result = {}
    
    for i in lst:
        result[i] = i * i
        
    return result

print(lst_dict([2, 3, 4]))

# 2) Keys → number
#Values → cube of number
 
def cube_num(nums):
    cube = {}
    
    for i in nums:
        cube[i] = i * i * i
        
    return cube

print(cube_num([2, 3, 4]))

# 3)Keys → number
# Values → "Even" or "Odd"

def even_odd(num):
    even_odd_num = {}
    
    for i in num:
        if(i % 2 == 0):
            even_odd_num[i] = "Even"
        else:
            even_odd_num[i] = "Odd"
            
    return even_odd_num

print(even_odd([1, 2, 3, 4]))

# 4)Keys → number
# Values → factorial of number

def fact_num(n):
    fact_result ={}
    
    for i in n:
        fact = 1
        
        for j in range(1, i + 1):
            fact *= j
            j += 1
            fact_result[i] = fact
    
    return fact_result

print(fact_num([1, 2, 3, 4, 5, 6, 7, 8]))

# 5) Keys -> word
# Values -> length of word
def len_word(word):
    length = {}
    for i in word:
        length[i] = len(i)
        
    return length

print(len_word(["python", "code", "AI", "Rakhi", "Magic", "Edit"]))

# 6)Keys → character
# Values → ASCII value

def ascii_val(val):
    value = {}
    
    for i in val:
        value[i] = ord(i)
        
    return value

print(ascii_val(["A", "B"]))

# 7)Keys → number
# Values → True if prime else False
def prime_num(number):
    prime_val = {}
    
    for i in number:
        if i > 1:
            for j in range(2, i):
                if i % j == 0:
                    prime_val[i] = False
                    break
            else:
                prime_val[i] = True
        
        else:
            prime_val[i] = False
    
    return prime_val 

print(prime_num([1, 2, 3]))

# 8)Keys → number
# Values → list of factors of that number
def factors_num(numbers):
    factors = {}
    for val in numbers:
        for i in range(1, val + 1):
            if(val % i == 0):
                factors[i] = i
                # i += 1
    return factors

print(factors_num([5, 6]))


# 9) Keys → number
# Values → sum of digits of that number

def sum_digit_num(numbers):
    sum_digit = {}
    
    for i in numbers:
        sum = 0
        var_num = i
        while var_num >0 :
            digit = var_num % 10
            sum += digit
            sum_digit[i] = sum
            var_num //= 10
            
    return sum_digit


print(sum_digit_num([23, 45]))

# 10)Keys → word
# Values → number of vowels in that word
def num_vowel(val):
    vowel_count ={}
    for i in val:
        count = 0
        char = "aeiouAEIOU"
        for var in i.lower():
            if var in char:
                count += 1
    
        vowel_count[i] = count
    return vowel_count

print(num_vowel(["apple", "sky"]))

# 11) Keys → number
# Values → number of digits
def num_digit_count(values):
    count_digit ={}

    for i in values:
        new_val = i
        count = 0
        while new_val > 0:
            last_digit = new_val % 10
            count += 1
            count_digit[i] = count
            new_val //= 10
            
    return count_digit

print(num_digit_count([23, 456, 7, 5678]))


# 12) Keys → number
# Values → reverse of number
def rev_num(numbers1):
    rev_val = {}
    
    for i in numbers1:
        rev = 0
        num_new = i
        while num_new > 0:
            last = num_new % 10
            rev = rev * 10 + last
            rev_val[i] = rev
            num_new //= 10
            
    return rev_val

print(rev_num([23, 543, 14345]))

# 13) Keys → number
# Values → True if palindrome else False
def palin_num(num1):
    palin ={}
    
    for i in num1:
        rev1 = 0
        val = i
        while val > 0:
            digit_last = val % 10
            rev1 = rev1 * 10 + digit_last
            val //= 10

            if i == rev1:
                palin[i] = "Palin"
            else:
                palin[i] = "Not"

    return palin

print(palin_num([121, 123, 1221]))

# 14) Keys → word
# Values → word in uppercase
def upper_val(val):
    upper_value = {}
    for i in val:
        new_var = 0
        new_var = i.upper()
    
        upper_value[i] = new_var
            
    return upper_value

print(upper_val(["python", "code", "c++", "khushi"]))
            

# 15) Keys → word
# Values → reversed word
def rev_word(val1):
    rev_val = {}
    for i in val1:
        rev_val[i] = i[::-1]
    
    return rev_val

print(rev_word(["apple", "sky"]))

# 16)Keys → number
# Values → list of multiples up to 5
def mul_num(num1):
    mul_val = {}
    
    for i in num1:
        multiples = []
        first = 1
        while first <= 5:
            multiples.append(i * first)
            first += 1
            mul_val[i] = multiples
    return mul_val
print(mul_num([2, 3]))

# 17) Keys → number
# Values → sum of even digits only
def sum_even(num3):
    sum_digit_even = {}
    for i in num3:
        sum = 0
        new_num1 = i
        while new_num1 > 0:
            last_num = new_num1 % 10
            if last_num % 2 == 0:
                sum += last_num
                
            sum_digit_even[i] = sum
            new_num1 //= 10

    return sum_digit_even

print(sum_even([1234, 2222, 1111]))

# 18)Keys → word
# Values → number of consonants
def count_consonants(val3):
    consonants ={}
    for i in val3:
        char = "aeiouAEIOU"
        count = 0
        for j in i.lower() :
            if j not in char:
                count += 1
            
            consonants[i] = count
            
    return consonants

print(count_consonants(["apple", "skies"]))

#19)Keys → number
# Values → Prime , Even , odd
def num_type(value):
    result_type ={}
    
    for i in value:
        if i > 1:
            for j in range(2, i):
                if i % j == 0:
                    result_type[i] = "NOt Prime"
                    
                    if i % 2 == 0:
                        result_type[i] = "Even"
                    else:
                        result_type[i] = "Odd"
                    break
                
            else:
                result_type[i] = "Prime"
        
        else:
            result_type[i] = "Odd"
    
    return result_type

print(num_type([1, 2, 3, 4]))

# 20)Keys → number
# Number ends with 0
def end_zero(num20):
    end = {}
    
    for i in num20:
        if i % 10 == 0:
            end[i] = True
        else:
            end[i] = False
            
    return end

print(end_zero([10, 15, 50]))

# 21) Keys → number
# Contains digit 5
def digit_five(num21):
    five ={}
    
    for i in num21:
        val20 = str(i)
        if "5" in val20:
            five[i] = True
            
        else:
            five[i] = False
            
    return five

print(digit_five([10, 15, 50, 23]))

# 22) Keys → word
# Values → dictionary of character frequency
def char_freq(val22):
    dict1 ={}
    for i in val22:
        dict2 ={}
        for j in i:
            if j in dict2:
                dict2[j] += 1
            else:
                dict2[j] = 1
                
        dict1[j] = dict2
        
    return dict1

print(char_freq(["apple", "Khushi"]))

# 23)Keys → number
# Sum of cubes of digits
def cube_sum(num23):
    cube_num = {}
    
    for i in num23:
        sum = 0
        var_second = i
        while var_second > 0:
            last_number =var_second % 10
            cubes = last_number * last_number * last_number
            sum += cubes
            cube_num[i] = sum
            var_second //= 10
            
    return cube_num

print(cube_sum([12, 34, 105]))

# 24) Keys → number
# Values → Armstrong or Not
def armstrong_num(num24):
    armstrong = {}
    for i in num24:
        second_num = i
        sum1 = 0
        while second_num > 0:
            num_last = second_num % 10
            multi = num_last ** 3
            sum1 += multi
            second_num = second_num // 10
            
        if i == sum1:
            armstrong[i]= "Armstrong"
        else:
            armstrong[i] = "Not Armstrong"
    
    return armstrong

print(armstrong_num([153, 152, 123]))

# 25) Keys → number
# Values → Product of digits
def prod_digit(num25):
    digit_prod = {}
    for i in num25:
        second_val = i
        prod = 1
        while second_val > 0:
            last_number_digit = second_val % 10
            prod *= last_number_digit
            digit_prod[i] = prod
            second_val //= 10
    
    return digit_prod

print(prod_digit([12, 34, 25]))

# 26) Keys → number
# Values → Largest digit in number
def large_num(num26):
    largest ={}
    for i in num26:
        large = 0
        for digit in str(i):
            if int(digit) > large:
                large = int(digit)
        
        largest[i] =large
        
    return largest

print(large_num([123, 234, 345]))

# 27) Keys → number
# Values → Count odd digits
def count_odd(num27):
    odd_digit = {}
    for i in num27:
        count = 0
        for j in str(i):
            if int(j) % 2 != 0:
                count += 1
                
            odd_digit[i] = count
            
    return odd_digit

print(count_odd([12345, 13579]))

# 28)Keys → word
# Values → word sorted alphabetically
def alpha_sort(val28):
    sort_letter = {}
    for i in val28:
        sorted_letters = sorted(i)
        sorted_word = ''.join(sorted_letters)
        
        sort_letter[i]= sorted_word 
        
    return sort_letter

print(alpha_sort(["python", "fruit"]))

# 29)Keys → number
# Values → list of Fibonacci numbers up to that number
def fibo_series(num29):
    fibo_result = {}
    
    for i in num29:
        fibo = []
        a, b = 0, 1
        while a <= i:
            fibo.append(a)
            a, b = b, a + b
        
        fibo_result[i] = fibo

    return fibo_result

print(fibo_series([5, 6]))

# 30) Keys → number
# Values →
# "Prime & Palindrome"
# "Prime"
# "Palindrome"
# "Normal"
def palin_prime(num30):
    last_result = {}
    for i in num30:
              # check prime
        if i > 1:
            for j in range(2, i):
                if i % j == 0:
                    is_prime = False
                    break
            else:
                is_prime = True
        
        else:
             is_prime = False
             
            # Palindrome
        rev30 = 0
        sec_num30 = i
        while sec_num30 > 0 :
            last_of_num  =  sec_num30 % 10
            rev30 = rev30 * 10 + last_of_num
            sec_num30 //= 10

            if i == rev30:
                is_palindrome = True
            else:
                is_palindrome = False
            
        if is_prime and is_palindrome:
                last_result[i] = "Prime & Palindrome"
                
        elif is_prime:
                last_result[i]= "Prime"
                
        elif is_palindrome:
                last_result[i] = "Palindrome"
                
        else:
                last_result[i] = "Normal"
                
    return last_result

print(palin_prime([11, 13, 121, 10]))

# 31) Keys → word
# Values → First and last character of words
def firts_last(val31):
    last = {}
    for i in val31:
        tup = ()
        tup = i[0], i[-1]
        last[i]= tup
        
    return last

print(firts_last(["apple", "sky"]))

# 32) Keys → numbers
# Values → Multiples up to 3 for each number
def multi_three(num32):
    multi = {}
    for i in num32:
        lst_multi = []
        sec_val = 1
        while sec_val <= 3:
            multiple = sec_val * i
            sec_val += 1
            lst_multi.append(multiple)
            multi[i] = lst_multi
            
    return multi

print(multi_three([2, 4]))

# 33) Keys → numbers
# Values → Check if number is even and divisible by 3
def even_three(num33):
    divisible = {}
    
    for i in num33:
        if i % 2 == 0:
            is_even = True
        else:
            is_even = False
        
        if i % 3 == 0:
            is_divisible = True
        else:
            is_divisible =False
            
        if is_even and is_divisible:
            divisible[i] = True
        else:
            divisible[i]= False
            
    return divisible

print(even_three([2, 3, 6, 9, 12, 18, 24, 27, 4]))

# 34) Keys → numbers
# Values → Sum of squares of digits
def sum_sqaure_digit(num34):
    sum_sqaure = {}
    for i in num34:
        sec = i
        sum_val = 0
        while sec > 0:
            digit_last_num = sec % 10
            sqaure = digit_last_num * digit_last_num
            sum_val += sqaure
            sum_sqaure[i] = sum_val
            sec //= 10
    
    return sum_sqaure

print(sum_sqaure_digit([12, 34]))

# 35) Keys → word
# Values → First vowel in each word
def first_vowel(val35):
    vowels_first = {}
    for i in val35:
        char_val = "aeiouAEIOU"
        for j in i.lower():
            if j in char_val:
                vowels_first[i] = j
                break   
            else:
                vowels_first[i]= None
    return vowels_first

print(first_vowel(["Apple", "sky"]))

# 36) Keys → numbers
# Values → Divisible by 2 and 5
def div_two_five(num36):
    two_five= {}
    for i in num36:
        if i % 2 == 0 and i % 5 == 0:
            two_five[i] = True
        else:
            two_five[i] = False
    
    return two_five

print(div_two_five([10, 15, 20]))

# 37) Keys → numbers
# Values → Multiple of 3 or 7
def three_seven(num37):
    seven_three = {}
    for i in num37:
        if i % 3 == 0 or i % 7 == 0:
            seven_three[i]= True
        else:
            seven_three[i] = None
            
    return seven_three

print(three_seven([3, 7, 10, 14]))

# 38) Keys → numbers
# Values → Greater than 50 and Even
def greater_even(num38):
    even_fifty = {}
    for i in num38:
        if i > 50 and i % 2 == 0:
            even_fifty[i]= True
        else:
            even_fifty[i] =False
            
    return even_fifty

print(greater_even([20, 60, 75]))

# 38) Keys → numbers
# Values → Multiply first and last digit
def multi_fist_last(num38):
    last_first = {}
    
    for i in num38:
        s = str(i)
        first = int(s[0])
        last = int(s[-1])
        last_first[i] = first * last
        
    return last_first

print(multi_fist_last([324569]))
