# 1. Function to add two numbers

def add(a, b):
    return a + b

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Sum =", add(a, b))


# 2. Function to find the square of a number

def square(n):
    return n * n

n = int(input("Enter a number: "))

print("Square =", square(n))


# 3. Function to check even or odd

def even_odd(n):
    if n % 2 == 0:
        return "Even"
    else:
        return "Odd"

n = int(input("Enter a number: "))

print(even_odd(n))


# 4. Function to find the largest of three numbers

def largest(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

print("Largest =", largest(a, b, c))


# 5. Function to calculate the factorial of a number

def factorial(n):
    if n < 0:
        return "Invalid number"

    fact = 1

    for i in range(1, n + 1):
        fact = fact * i

    return fact

n = int(input("Enter a number: "))

print("Factorial =", factorial(n))