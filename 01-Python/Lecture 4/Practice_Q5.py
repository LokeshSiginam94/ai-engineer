employees = {
    "Ravi": 35000,
    "Arjun": 45000,
    "Priya": 50000
}

# Display employee names
print("Employee Names:", list(employees.keys()))

# Display salaries
print("Salaries:", list(employees.values()))

# Display employee-salary pairs
print("Employee Pairs:", list(employees.items()))

# Access the first employee-salary pair
print("First Employee:", list(employees.items())[0])

# Update Ravi's salary
employees.update({"Ravi": 40000})

# Add two new employees
employees.update({"Lokesh": 150000, "Pandu": 200000})

# Display updated employees
print("Updated Employees:", list(employees.items()))

# Display total number of employees
print("Total Employees:", len(employees))