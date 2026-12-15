# 1. Positive, Negative or Zero

number = int(input("Enter a number: "))

if number > 0:
    print("Positive Number")
elif number < 0:
    print("Negative Number")
else:
    print("Zero")


# 2. Even or Odd

if number % 2 == 0:
    print("Even")
else:
    print("Odd")


# 3. Largest of Three Numbers

n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))
n3 = int(input("Enter third number: "))

if n1 >= n2 and n1 >= n3:
    print("Largest number:", n1)
elif n2 >= n1 and n2 >= n3:
    print("Largest number:", n2)
else:
    print("Largest number:", n3)


# 4. Voting Eligibility

age = int(input("Enter your age: "))

if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")


# 5. Student Grade Calculator

student_name = input("Enter student name: ")

m1 = float(input("Enter subject 1 marks: "))
m2 = float(input("Enter subject 2 marks: "))
m3 = float(input("Enter subject 3 marks: "))
m4 = float(input("Enter subject 4 marks: "))
m5 = float(input("Enter subject 5 marks: "))

total = m1 + m2 + m3 + m4 + m5
percentage = (total / 500) * 100

print("Student Name:", student_name)
print("Total Marks:", total)
print(f"Percentage: {percentage:.2f}%")

if percentage >= 90:
    print("Grade A")
elif percentage >= 80:
    print("Grade B")
elif percentage >= 60:
    print("Grade C")
else:
    print("Average")