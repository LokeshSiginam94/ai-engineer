# Student Marks Calculator

name = input("Enter student name: ")

m1 = float(input("Enter subject 1 marks: "))
m2 = float(input("Enter subject 2 marks: "))
m3 = float(input("Enter subject 3 marks: "))
m4 = float(input("Enter subject 4 marks: "))
m5 = float(input("Enter subject 5 marks: "))

total = m1 + m2 + m3 + m4 + m5
percentage = (total / 500) * 100

print("\n----- Student Result -----")
print(f"Student Name: {name}")
print(f"Total Marks: {total}/500")
print(f"Percentage: {percentage:.2f}%")