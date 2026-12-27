# Q3. Student Record Management
# Create a program that accepts a student's name, roll number and marks.
# Store the details in students.txt.
# Add three student records without deleting previous records.
# Read and display all stored records.
# Expected file content: 101, Rahul, 85 / 102, Priya, 92 / 103, Arjun, 78
# Append mode preserves records already in the file.
with open("students.txt", "a") as file:
    for i in range(3):
        roll = input("Roll number: ")
        name = input("Name: ")
        marks = input("Marks: ")
        file.write(f"{roll}, {name}, {marks}\n")
# Reopen in read mode to display all records.
with open("students.txt", "r") as file:
    print(file.read())