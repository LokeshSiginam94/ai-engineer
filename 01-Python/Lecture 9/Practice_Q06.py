# Q6. Company Salary Management System
# Create a class named Employee with:
# - Class attributes: company name and bonus percentage (10%).
# - Instance attributes: employee name and salary.
# Create change_company(name) and update_bonus(percentage) class methods;
# calculate_salary() instance method to calculate salary including bonus;
# and validate_salary(salary) static method to check whether salary is positive.
# Create two employees with salaries of 40000 and 60000. Change the bonus
# percentage to 15% using a class method and show salaries before and after.
class Employee:
    company_name = "ABC Company"
    bonus_percentage = 10
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    @classmethod
    def change_company(cls, name):
        cls.company_name = name
    @classmethod
    def update_bonus(cls, percentage):
        cls.bonus_percentage = percentage
    def calculate_salary(self):
        # The shared percentage affects both employees.
        return self.salary * (1 + self.bonus_percentage / 100)
    @staticmethod
    def validate_salary(salary):
        return salary > 0
employee1 = Employee("Employee 1", 40000)
employee2 = Employee("Employee 2", 60000)
print("Before bonus update:")
print(employee1.name, employee1.calculate_salary())
print(employee2.name, employee2.calculate_salary())
Employee.update_bonus(15)
print("After bonus update:")
print(employee1.name, employee1.calculate_salary())
print(employee2.name, employee2.calculate_salary())
print("Salary is positive:", Employee.validate_salary(employee1.salary))
