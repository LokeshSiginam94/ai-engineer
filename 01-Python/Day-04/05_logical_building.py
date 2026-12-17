# 1. Prime Number Checker

number = int(input("Enter a number: "))

is_prime = True

if number <= 1:
    is_prime = False
else:
    for i in range(2, number):
        if number % i == 0:
            is_prime = False
            break

if is_prime:
    print("Prime number")
else:
    print("Not a prime number")


# 2. Count the Digits

number = int(input("Enter a positive number: "))
count = 0

while number > 0:
    count += 1
    number //= 10

print("Number of digits:", count)


# 3. Sum of Digits

number = int(input("Enter a positive number: "))
total = 0

while number > 0:
    digit = number % 10
    total += digit
    number //= 10

print("Sum of digits:", total)


# 4. Reverse a Number

number = int(input("Enter a positive number: "))
reverse = 0

while number > 0:
    digit = number % 10
    reverse = reverse * 10 + digit
    number //= 10

print("Reversed number:", reverse)


# 5. Palindrome Checker

number = int(input("Enter a positive number: "))
original = number
reverse = 0

while number > 0:
    digit = number % 10
    reverse = reverse * 10 + digit
    number //= 10

if original == reverse:
    print("Palindrome number")
else:
    print("Not a palindrome number")