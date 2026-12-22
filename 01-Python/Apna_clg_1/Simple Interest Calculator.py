P = float(input("Enter principal amount: "))
R = float(input("Enter interest rate: "))
T = float(input("Enter time in years: "))

SI = (P * R * T) / 100
amount = P + SI

print("Simple Interest:", SI)
print("Total Amount:", amount)