# Q1. Employee Salary Calculator
# Create a function calculate_salary(basic_salary, bonus_percent, deduction).
# Calculate the bonus amount, calculate the gross salary, subtract the
# deduction, and return the final salary. Call it for three employees.
# Example input: 30000, 10, 2000. Expected: Final salary: 31000

def calculate_salary(basic_salary, bonus_percent, deduction):
    # Compute bonus and gross salary before deducting the amount.
    bonus = basic_salary * bonus_percent / 100
    gross_salary = basic_salary + bonus
    return gross_salary - deduction

print("Final salary:", calculate_salary(30000, 10, 2000))
print("Final salary:", calculate_salary(40000, 5, 1000))
print("Final salary:", calculate_salary(50000, 8, 3000))