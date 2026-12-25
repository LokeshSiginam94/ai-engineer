# Collect employee details
emp_name = input("Enter your name: ")
emp_id = int(input("Enter your ID: "))
emp_salary = float(input("Enter your monthly salary: "))
emp_status = input("Permanent employee (True/False): ") == "True"

# Pending joining date
emp_joining_date = None

# Print employee details
print("\n--- Employee Profile ---")
print("Employee Name:", emp_name)
print("Employee ID:", emp_id)
print("Monthly Salary:", emp_salary)
print("Permanent Status:", emp_status)
print("Joining Date:", emp_joining_date)

# Print data types
print("\n--- Data Types ---")
print("Employee Name:", type(emp_name))
print("Employee ID:", type(emp_id))
print("Monthly Salary:", type(emp_salary))
print("Permanent Status:", type(emp_status))
print("Joining Date:", type(emp_joining_date))