# Collect student details
name = input("Enter your name: ")
college = input("Enter your college name: ")
branch = input("Enter your branch: ")
roll_number = input("Enter your roll number: ")

# Combine all details into a single string
details = ("Hello, " + name +
           "\nCollege: " + college +
           "\nBranch: " + branch +
           "\nRoll Number: " + roll_number)

# Display student details
print("\n--- Student Details ---")
print(details)

# Display total string length
print("Total Length:", len(details))