# 1. Arithmetic Calculator

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)

if b != 0:
    print("Division:", a / b)
    print("Modulo:", a % b)
else:
    print("Cannot divide by zero")


# 2. Temperature Converter

celsius = float(input("Enter Celsius: "))
fahrenheit = (celsius * 9/5) + 32

print(f"Fahrenheit: {fahrenheit:.2f}")

fahrenheit = float(input("Enter Fahrenheit: "))
celsius = (fahrenheit - 32) * 5/9

print(f"Celsius: {celsius:.2f}")


# 3. Simple Interest Calculator

principal = float(input("Enter principal amount: "))
rate = float(input("Enter interest rate: "))
time = float(input("Enter time in years: "))

interest = (principal * rate * time) / 100
final_amount = principal + interest

print(f"Simple Interest: {interest:.2f}")
print(f"Final Amount: {final_amount:.2f}")


# 4. BMI Calculator

weight = float(input("Enter weight in kg: "))
height = float(input("Enter height in metres: "))

if weight > 0 and height > 0:
    bmi = weight / height ** 2
    print(f"BMI: {bmi:.2f}")
else:
    print("Invalid weight or height")


# 5. AI Model Accuracy Calculator

total = int(input("Enter total predictions: "))
correct = int(input("Enter correct predictions: "))

if total > 0 and 0 <= correct <= total:
    accuracy = (correct / total) * 100
    print(f"Model Accuracy: {accuracy:.2f}%")
else:
    print("Invalid prediction counts")