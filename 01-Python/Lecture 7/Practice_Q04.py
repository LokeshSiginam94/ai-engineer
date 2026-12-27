# Q4. Daily Study Progress Tracker
# Create progress.txt. Initially write:
# Day 1: Variables - Completed
# Day 2: Strings - Completed
# Append Day 3 and Day 4 progress; display the complete file.
# Overwrite it with Python Basics Completed.
# Create certificate.txt using exclusive creation mode, which raises
# FileExistsError if the file already exists.
# Write the first two days.
with open("progress.txt", "w") as file:
    file.write("Day 1: Variables - Completed\nDay 2: Strings - Completed\n")
# Append two more days, then read the complete log.
with open("progress.txt", "a") as file:
    file.write("Day 3: Lists - Completed\nDay 4: Dictionaries - Completed\n")
with open("progress.txt", "r") as file:
    print(file.read())
# Write mode replaces the old contents.
with open("progress.txt", "w") as file:
    file.write("Python Basics Completed")
# Exclusive creation does not overwrite an existing certificate.
try:
    with open("certificate.txt", "x") as file:
        file.write("Python Basics Completed")
except FileExistsError:
    print("certificate.txt already exists")