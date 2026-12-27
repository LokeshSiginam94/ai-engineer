# Q1. Employee Management System
# Create a class named Employee with the following attributes:
# Employee ID, Employee name, Department, Monthly salary.
# Use a parameterized constructor to initialize these attributes.
# Create three employee objects with different details and display their information.

class Employee:
    # Store the values separately on each instance.
    def __init__(self, employee_id, name, department, salary):
        self.employee_id = employee_id
        self.name = name
        self.department = department
        self.salary = salary

# Create three objects with different details.
employees = [Employee(101, "Rahul", "AI Engineering", 45000),
Employee(102, "Priya", "Finance", 50000),
Employee(103, "Asha", "Operations", 42000)]
for employee in employees:
    print("Employee ID:", employee.employee_id)
    print("Name:", employee.name)
    print("Department:", employee.department)
    print("Salary:", employee.salary)
    print()