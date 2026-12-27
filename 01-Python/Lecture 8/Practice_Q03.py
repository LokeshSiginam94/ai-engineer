# Q3. Company Employee Counter
# Create a class named Employee with:
# Class attributes: company_name = "Tech Solutions", employee_count = 0.
# Instance attributes: name, employee ID and salary.
# Create three employee objects and automatically increase the count whenever an object is created.
# Change the company name to "AI Solutions" using the class.
# Display the updated company name for all employees and the total employee count.

class Employee:
    company_name = "Tech Solutions"
    employee_count = 0

    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary
        Employee.employee_count += 1

first = Employee("Rahul", 101, 45000)
second = Employee("Priya", 102, 50000)
third = Employee("Asha", 103, 42000)
Employee.company_name = "AI Solutions"
# Class attribute lookup shares the updated name across instances.
for employee in (first, second, third):
    print(employee.name, "- Company:", employee.company_name)
print("Total employees:", Employee.employee_count)