#Questiton 1: Even and odd number
#i need to go through each  number and decide whether it is even or old then store in the correct list
#Take each number one by one
#check condition
#store result
numbers = [10,501, 22, 37, 100, 999, 87, 351]
even_numbers =[]
odd_numbers = []
for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)
    else: 
        odd_numbers.append(num)
#print both lists
print("Even numbers: ", even_numbers)
print("Odd numbers: ", odd_numbers)
#
# Question 2 : Prime numbers 
# i need to go through each number and decide whether it is prime number contain in the python list
#take each number one by one
# check condition
#store result
numbers = [10,501,22,37,100,999,87,351]
prime_numbers =[]
for num in numbers:
    if num > 1:
        is_prime = True
        for i in range(2,num) :
            if num % i ==0:
                is_prime = False
                break
        if is_prime :
            prime_numbers.append(num)
print("Prime numbers: ", prime_numbers)
print("Prime count: ", len(prime_numbers))
#
def is_happy (number):
    seen = set()

    while number != 1 and number not in seen:
        seen.add(number)
        total = 0

        while number > 0:
            digit = number % 10
            total += digit * digit
            number //= 10
        number = total
    return number == 1
# Question 3: Happy numbers
numbers = [10, 501,22,37,100,999,87,351]
happy_numbers =[]

for num in numbers:
    if is_happy(num):
        happy_numbers.append(num)
    print("Happy numbers:", happy_numbers)
    print("Happy count:", len(happy_numbers))
#
#Question 4: First and last digit
#i need to go through each number and decide to find sum of the first and last digit of an integer
#take each number one by one
#check condition
#store result
numbers = 12345
last_digit = numbers %10

first_digit = numbers
while first_digit >= 10:
    first_digit //= 10

digit_sum = first_digit + last_digit

print("First digit:", first_digit)
print("Last digit:", last_digit)
print("Sum of first and last digit:", digit_sum)
#
#Question 5: coin sum
#define available coins
#define target amount
#try all possible combinations
#check if sum equals 10
#store result
count = 0

for one in range(0,11):
    for two in range(0,6):
        for five in range(0,3):
            for ten in range(0,2):
                amount = one*1 + two*2 + five*5 + ten*10
                if amount == 10:
                    print("1Rs:", one, "2Rs:", two, "5Rs:",five, "10Rs:", ten)
                    count += 1

print("Total ways:", count)
#
#Question 6: Duplicates in 3 lists

list1 =['milk','butter', 'fruits', 'bread']
list2 =['btter', 'cheese', 'milk']
list3 =['milk', 'butter', 'jam']

duplicates = []

for item in list1 :
    if item in list2 and item in list3 :
        duplicates.append(item)

print("Duplicate element:", duplicates)
#
#Question 7: first non-repeating element
#go through each element in the list
#count how many times it appears
#find the first element with count 1
elements = [4, 5, 1, 2, 0,4]

for item in elements:
    if elements.count(item) == 1:
        print ("First non-repeating element:", item)
        break

# Question 8: Minimum element in a sorted list
#minumum element =[2]
#given list is sorted
#in a sorted list the smallest element is at the first position
#access the first element of the list
#store in minimum value
rotated_list = [4, 5, 6, 7,  0, 1, 2]

minimum = rotated_list[0]

for i in range(1, len(rotated_list)) :
    if rotated_list[i] < minimum:
        minimum = rotated_list[i]

print("Minimum element:", minimum)
#
#Question 9: Triplet sum target value 59
#i need to go through the each number and decide to find the triplet value
#take each number one by one
#check condition
#store result 
numbers =[10, 20, 30, 9]
found = False

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        for k in range(j + 1, len(numbers)):
            if numbers[i] + numbers[j] + numbers[k] == 59:
             print("Triplet found:", numbers[i], numbers[j], numbers[k])
             found= True
             break
        if found: 
           break
    if found:
       break
if not found:
     print("No triplet found")
#
#Question 10: Sub list with sum zero
#i need to go through each number and decide to find the sub list with sum equal to zero
#take each number one by one
#check condition
#store result
numbers = [4, 2, -3, 1, 6]
found = False

for i in range(len(numbers)):
    current_sum = 0
    for j in range(i, len(numbers)):
        current_sum += numbers[j]
        if current_sum == 0:
            found = True
            break
    if found:
        break

print("Sub-list with sum 0 exists:", found) 
