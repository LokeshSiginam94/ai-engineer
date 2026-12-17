# 1. Number Checker

number = int(input("Enter the number: "))

if number > 0:
    print(f"{number} is a positive number")
elif number < 0:
    print(f"{number} is a negative number")
else:
    print("Zero")


# 2. Largest Number

n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))
n3 = int(input("Enter third number: "))

if n1 >= n2 and n1 >= n3:
    print(f"{n1} is largest")
elif n2 >= n1 and n2 >= n3:
    print(f"{n2} is largest")
else:
    print(f"{n3} is largest")


# 3. Divisibility Checker

numb = int(input("Enter the number: "))

if numb % 5 == 0 and numb % 11 == 0:
    print("Divisible by 5 and 11")
else:
    print("Not divisible by both")


# 4. Electricity Bill Calculator

units = int(input("Enter electricity units: "))

if units < 0:
    print("Invalid units")
elif units <= 100:
    print("Your bill is:", units * 2)
elif units <= 200:
    print("Your bill is:", units * 4)
else:
    print("Your bill is:", units * 6)


# 5. Internship Eligibility Checker

cgpa = float(input("Enter your CGPA: "))
backlogs = int(input("Enter number of backlogs: "))
python_knowledge = input("Yes or No: ").strip().lower()

if cgpa >= 7.5 and backlogs == 0 and python_knowledge == "yes":
    print("You are eligible for internship")
else:
    print("You are not eligible for internship")