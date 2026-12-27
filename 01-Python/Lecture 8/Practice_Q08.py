# Q8. Employee Registration Validator
# Create Employee with name, age, email and salary.
# Static methods validate age (18 to 60), email (@ and .com)
# and salary (greater than zero). validate_employee calls all three.

class Employee:
    def __init__(self, name, age, email, salary):
        self.name = name
        self.age = age
        self.email = email
        self.salary = salary

    @staticmethod
    def validate_age(age):
        return 18 <= age <= 60

    @staticmethod
    def validate_email(email):
        return "@" in email and email.endswith(".com")

    @staticmethod
    def validate_salary(salary):
        return salary > 0

    def validate_employee(self):
        age_valid = self.validate_age(self.age)
        email_valid = self.validate_email(self.email)
        salary_valid = self.validate_salary(self.salary)
        print("Age valid:", age_valid, "Email valid:", email_valid)
        print("Salary valid:", salary_valid)
        valid = age_valid and email_valid and salary_valid
        print("Registration successful." if valid else "Registration failed.")
        return valid

employee = Employee("Arjun", 23, "arjun@gmail.com", 45000)
employee.validate_employee()