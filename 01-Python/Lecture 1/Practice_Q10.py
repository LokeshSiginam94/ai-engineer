# Collect employee details
name = input("Enter your name: ")
salary = float(input("Enter your basic salary: "))

# Calculate allowances and deductions
hra = (salary * 20) / 100
da = (salary * 10) / 100
pf = (salary * 12) / 100

# Calculate salary
gross_salary = salary + hra + da
net_salary = gross_salary - pf
annual_salary = net_salary * 12

# Display employee salary details
print("\n--- Employee Salary Details ---")
print("Employee Name:", name)
print("Basic Salary:", salary)
print("HRA:", hra)
print("DA:", da)
print("PF Deduction:", pf)
print("Gross Salary:", gross_salary)
print("Net Salary:", net_salary)
print("Annual Salary:", annual_salary)

# Display net salary in both formats
print("Net Salary (Integer):", int(net_salary))
print("Net Salary (Float):", float(net_salary))