# employees = (101, 105, 108, 112, 105, 120, 105)
# Accept an employee ID from the user.
# • Search for the ID using linear search.
# • Display all matching index positions.
# • Count the total occurrences.
# • Display "Employee not found" if the ID does not exist.
# Example input: 105
# Expected output:
# Found at index: 1
# Found at index: 4
# Found at index: 6
# Total occurrences: 3
# Hint: Loop traversal, index variable, equality operator, counter.

employees = (101, 105, 108, 112, 105, 120, 105)

employee_id = int(input("Enter employee ID: "))
count = 0

for i in range(len(employees)):
    if employees[i] == employee_id:
        print("Found at index:", i)
        count += 1

if count == 0:
    print("Employee not found")
else:
    print("Total occurrences:", count)