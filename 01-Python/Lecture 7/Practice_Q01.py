# Q1. Employee Record Reader
# Create employee.txt containing: Name: Rahul, Employee ID: 1025,
# Department: AI Engineering, Salary: 45000 (each on its own line).
# Open in read mode and display the entire content using read().
# Close and reopen it, then display only the first 12 characters and close.

# Create the sample once without overwriting an existing record.
try:
    file = open("employee.txt", "x")
    file.write("Name: Rahul\nEmployee ID: 1025\nDepartment: AI Engineering\nSalary: 45000")
    file.close()
except FileExistsError:
    pass

# Reopening resets the file pointer to the start.
file = open("employee.txt", "r")
print(file.read())
file.close()
file = open("employee.txt", "r")
print(file.read(12))
file.close()