weight = float(input("Enter weight in kg: "))
height = float(input("Enter height in meters: "))

BMI = weight / (height ** 2)

print("BMI:", round(BMI, 2))

if BMI < 18.5:
    print("Category: Underweight")
elif BMI < 25:
    print("Category: Normal")
elif BMI < 30:
    print("Category: Overweight")
else:
    print("Category: Obese")