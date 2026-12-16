# 1. Sum of two numbers
n1 = input("Enter first number: ")
n2 = input("Enter second number: ")

print(int(n1) + int(n2))


# 2. Integer and float conversion
number = 25.98
converted = int(number)

print(converted)
print(type(converted))

numb2 = 25
converted = float(numb2)

print(converted)
print(type(converted))


# 3. String conversion
num = 999
conv = str(num)

print(f"My lucky number is {conv}")


# 4. Boolean conversion
print(bool(0))
print(bool(1))
print(bool(-5))
print(bool(""))
print(bool("Python"))


# 5. Total cost
price = float(input("Enter price: "))
quantity = int(input("Enter quantity: "))

total_cost = price * quantity

print(f"Total cost: Rs. {total_cost:.2f}")
print(type(total_cost))