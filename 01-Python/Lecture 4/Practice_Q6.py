subjects = {}

# Accept three subjects and marks
subject1 = input("Enter subject 1: ")
marks1 = float(input("Enter marks: "))

subject2 = input("Enter subject 2: ")
marks2 = float(input("Enter marks: "))

subject3 = input("Enter subject 3: ")
marks3 = float(input("Enter marks: "))

# Store subjects and marks
subjects.update({subject1: marks1})
subjects.update({subject2: marks2})
subjects.update({subject3: marks3})

# Search for a subject
search_subject = input("Enter subject to search: ")
result = subjects.get(search_subject)

if result is None:
    print("Subject not found")
else:
    print("Marks:", result)

# Update an existing subject
update_subject = input("Enter subject to update: ")

if update_subject in subjects:
    new_marks = float(input("Enter new marks: "))
    subjects.update({update_subject: new_marks})
else:
    print("Subject not found")

# Display final dictionary
print("Final Dictionary:", subjects)