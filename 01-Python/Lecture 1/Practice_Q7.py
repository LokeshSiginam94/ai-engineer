# Collect student details
name = input("Enter your name: ")
cgpa = float(input("Enter your CGPA: "))
attendance = float(input("Enter your attendance (%): "))
backlogs = int(input("Enter number of backlogs: "))
suspended = input("Are you suspended (Yes/No): ").lower() == "yes"

# Check placement eligibility
eligible = cgpa >= 7.5 and attendance >= 75 and backlogs == 0 and not suspended

# Display result
print("--- Placement Eligibility ---")
print("Hello", name)
print("Eligible for placements:", eligible)