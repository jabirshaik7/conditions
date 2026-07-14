# write a program to check whwther a number is prime?

num = 17
is_prime = True

if num <= 1:
    is_prime = False
    
else:
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break 
        
if is_prime:
    print("Prime Number")
else:
    print("Not a prime Number")
    
    
#Write a program to display a student's grade and pass/fail result.    

marks = 78

if marks >= 90:
    grade = "A"
elif marks >= 75:
    grade = "B"
    
elif marks >= 60:
    grade = "C"
    
elif marks >= 40:
    grade = "D"
else:
    grade == "F"
    
if grade == "F":
    print("Result : Fail")
else:
    print("Result : Pass")
    
print("Grade:", grade)

#write a program to count positive, negative, and zero values in a list?

numbers = [10, -5, 0, 20, -8, 0, 15]

Positive = 0
Negative = 0
Zero = 0

for num in numbers:
    if num > 0:
        positive += 1
    elif num < 0:
        negative += 1
    else:
        zero += 1
        
print("Positive :", positive)
print("negative :", negative)
print("Zero :", zero)

#Write a program to find the largest number in a list without using max().

numbers = [25, 78, 45, 90, 12]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("Largest number: ", largest)        


#Write a python program to perform an ATM withdrawal using conditions?

balance = 10000

while True:
    amount = int(input("Enter withdrawal amount: "))
    
    if amount <= 0:
        print("Invalid Amount")
        
    elif amount > balance:
        print("Insufficient Balance")
        
    elif amount % 100 != 0:
        print("Enter amount in multiples of 100")
        
    else:
        balance -= amount
        print("withdrawal Successful")
        print("Remaining Balance :", balance)
        break

#Write a program to print numbers divisible by both 3 and 5 between 1 and 100?

for num in range(1, 101):
    if num % 3 == 0 and num % 5 == 0:
        print(num)
        
#write a python program that allows only three password attempts?

correct_password = "python123"
attempt = 1

while attempt <= 3:
    password = input("enter password: ")
    
    if password == correct_password:
        print("Login Successful")
        break
    else:
        print("Wrong Password")
        
    attempt += 1
    
if attempt > 3:
    print("Account Locked")
    
    
#Write a program to calculate the sum of even and odd numbers separately.    
    
numbers = [10, 15, 20, 25, 30, 35]

even_sum = 0
odd_sum = 0

for num in numbers:
    if num % 2 == 0:
        even_sum += num
    else:
        odd_sum += num

print("Even Sum:", even_sum)
print("Odd Sum:", odd_sum)

#Write a Python program to reverse a number and check whether it is a palindrome.

num = 121
original = num
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

if original == reverse:
    print("Palindrome Number")
else:
    print("Not a Palindrome Number")
    
    
#Write a Python program to guess a secret number using a while loop and conditions.

secret_number = 25

while True:
    guess = int(input("Guess the number: "))

    if guess > secret_number:
        print("Too High")

    elif guess < secret_number:
        print("Too Low")

    else:
        print("Correct Guess")
        break