# 1. Print numbers from 1 to 10
print("Numbers from 1 to 10:")

for i in range(1, 11):
    print(i)


# 2. Print even numbers from 1 to 20
print("Even numbers from 1 to 20:")

for i in range(1, 21):
    if i % 2 == 0:
        print(i)


# 3. Multiplication table of a given number
number = int(input("Enter a number: "))

for i in range(1, 11):
    print(number, "x", i, "=", number * i)


# 4. Calculate the sum of numbers from 1 to 100
total = 0

for i in range(1, 101):
    total = total + i

print("Sum =", total)


# 5. Print numbers from 10 to 1 using while loop
print("Numbers from 10 to 1:")

i = 10

while i >= 1:
    print(i)
    i = i - 1