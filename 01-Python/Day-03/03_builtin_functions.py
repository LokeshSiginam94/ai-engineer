# 1. Data types
integer = 18
decimal = 14.5
name = "Lokesh"
boolean = True

print(type(integer))
print(type(decimal))
print(type(name))
print(type(boolean))


# 2. Length of a string
name1 = input("Enter your name: ")
print(len(name1))


# 3. Absolute difference
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

absolute_diff = abs(num1 - num2)
print("Absolute difference:", absolute_diff)


# 4. Rounding
number = float(input("Enter decimal number: "))

print(round(number, 2))
print(round(number, 3))


# 5. Marks calculation
marks = [85, 92, 76, 88, 95]

maximum = max(marks)
minimum = min(marks)
total = sum(marks)
average = total / len(marks)

print("Maximum:", maximum)
print("Minimum:", minimum)
print("Total:", total)
print("Average:", round(average, 2))