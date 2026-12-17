# 1. Nested Eligibility Checker

age = int(input("Enter your age: "))
cgpa = float(input("Enter your CGPA: "))

if age >= 18:
    if cgpa >= 7.5:
        print("You are eligible")
    else:
        print("Insufficient CGPA")
else:
    print("Age requirement not met")


# 2. Multiplication Tables

for i in range(1, 6):
    print(f"Multiplication table of {i}")

    for j in range(1, 11):
        print(f"{i} x {j} = {i * j}")

    print()


# 3. Square Star Pattern

for i in range(5):
    for j in range(5):
        print("*", end=" ")
    print()


# 4. Number Triangle Pattern

for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()


# 5. Matrix Sum

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

total = 0

for row in matrix:
    for value in row:
        total += value

print("Matrix sum:", total)