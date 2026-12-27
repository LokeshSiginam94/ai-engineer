# Q3. AI Engineer Employee System
# Implement multilevel inheritance: Person (name, age), Employee (ID, salary),
# and AIEngineer (skills, experience). Create methods in each class to display
# personal, employment and technical details. Access all three from an
# AIEngineer object without duplicating code.

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_personal(self):
        print("Name:", self.name)
        print("Age:", self.age)

class Employee(Person):
    def __init__(self, name, age, employee_id, salary):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.salary = salary

    def display_employment(self):
        print("Employee ID:", self.employee_id)
        print("Salary:", self.salary)

class AIEngineer(Employee):
    def __init__(self, name, age, employee_id, salary, skills, experience):
        super().__init__(name, age, employee_id, salary)
        self.skills = skills
        self.experience = experience

    def display_technical(self):
        print("Skills:", ", ".join(self.skills))
        print("Experience:", self.experience, "years")

engineer = AIEngineer("Rahul", 23, 101, 60000, ["Python", "Machine Learning"], 2)
engineer.display_personal()
engineer.display_employment()
engineer.display_technical()