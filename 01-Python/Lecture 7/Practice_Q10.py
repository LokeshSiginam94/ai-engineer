# Q10. Temporary File Management System
# Create three functions:
# - create_temp_file() - creates temp.txt and stores temporary data.
# - read_temp_file() - reads and displays the stored data.
# - delete_temp_file() - asks for user confirmation before deleting the file.
# If the user enters yes, delete the temporary file. Otherwise, preserve it.

import os

def create_temp_file():
    # Write the temporary data to a file.
    with open("temp.txt", "w") as file:
        file.write("Temporary processing data")
    print("Temporary file created successfully.")

def read_temp_file():
    with open("temp.txt", "r") as file:
        print("Stored data:", file.read())

def delete_temp_file():
    # Remove the file only after the user agrees.
    answer = input("Do you want to delete the file? ")
    if answer.lower() == "yes":
        os.remove("temp.txt")
        print("Temporary file deleted successfully.")
    else:
        print("Temporary file preserved.")

create_temp_file()
read_temp_file()
delete_temp_file()