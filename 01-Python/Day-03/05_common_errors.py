# 1. Handle ValueError

try:
    number = int(input("Enter an integer: "))
    print("Number:", number)

except ValueError:
    print("Please enter a valid integer")


# 2. Handle ZeroDivisionError

try:
    a = 10
    b = 0
    print(a / b)

except ZeroDivisionError:
    print("Cannot divide by zero")


# 3. Handle TypeError

try:
    name = "Lokesh"
    age = 21
    print(name + age)

except TypeError:
    print("Cannot add a string and an integer")


# 4. Handle NameError

try:
    print(student_marks)

except NameError:
    print("Variable is not defined")


# 5. Calculator with Exception Handling

try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    print("Addition:", a + b)
    print("Subtraction:", a - b)
    print("Multiplication:", a * b)
    print("Division:", a / b)

except ValueError:
    print("Please enter valid numbers")

except ZeroDivisionError:
    print("Cannot divide by zero")

finally:
    print("Calculator execution completed")