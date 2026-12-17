# 1. Even Numbers

for i in range(2, 51, 2):
    print(i)


# 2. Multiplication Table

number = int(input("Enter the number: "))

for i in range(1, 11):
    print(number, "x", i, "=", number * i)


# 3. Sum of Natural Numbers

n = int(input("Enter a positive integer: "))

total = 0
i = 1

while i <= n:
    total += i
    i += 1

print("Sum:", total)


# 4. Factorial

number = int(input("Enter a non-negative integer: "))

factorial = 1

for i in range(1, number + 1):
    factorial *= i

print("Factorial:", factorial)


# 5. Reverse Counting

number = int(input("Enter a positive integer: "))

while number >= 1:
    print(number)
    number -= 1