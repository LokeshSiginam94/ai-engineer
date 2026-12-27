# Q2. Employee Record Deletion
# Create Employee with employee ID, name, department and temporary access code.
# Create and display two records. Delete the first employee's temporary code,
# verify other attributes remain, and delete the second employee object.
# Access the deleted attribute and object separately and observe the errors.

class Employee:
    def __init__(self, employee_id, name, department, access_code):
        self.employee_id = employee_id
        self.name = name
        self.department = department
        self.access_code = access_code

first = Employee(1, "Asha", "AI", "TEMP1")
second = Employee(2, "Ravi", "IT", "TEMP2")
print(vars(first))
print(vars(second))
del first.access_code
print("Remaining:", vars(first))
del second

# Catch each error so both demonstrations can run.
try:
    print(first.access_code)
except AttributeError as error:
    print(type(error).__name__, error)

try:
    print(second)
except NameError as error:
    print(type(error).__name__, error)