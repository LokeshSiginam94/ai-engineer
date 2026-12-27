# Q7. Programming Language Migration
# Create course.txt containing:
# Java is a programming language.
# I am learning Java.
# Java is used for application development.
# I practice Java every day.
# Create update_language(old, new) to read the file, count the old
# language, replace every Java with Python, save it to the same file,
# and display the number of replacements.
# Expected: Replacements made: 4; File updated successfully.
# Set up the sample file.
with open("course.txt", "w") as file:
    file.write("Java is a programming language.\nI am learning Java.\n")
    file.write("Java is used for application development.\nI practice Java every day.\n")
# Read, count and replace before writing the updated content.
def update_language(old, new):
    with open("course.txt", "r") as file:
        content = file.read()
    count = content.count(old)
    updated = content.replace(old, new)
    with open("course.txt", "w") as file:
        file.write(updated)
    print("Replacements made:", count)
    print("File updated successfully.")
update_language("Java", "Python")