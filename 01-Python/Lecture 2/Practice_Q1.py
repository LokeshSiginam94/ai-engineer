# Accept the employee's first name, last name and employee ID from the user.
# • Combine them to generate a username.
# • Display the full name.
# • Display the username length.
# Example:
# First name: Lokesh
# Last name: Siginam
# Employee ID: 101
# Username: Lokesh_Siginam_101
# Username length: 18
# Hint: Concatenation, len(), input().

First_name=input("Enter Your First Name:")
Second_name=input("Enter Your Second Name:")
emp_ID=int(input("Enter Your ID:"))
username=First_name+"_"+Second_name+"_"+str(emp_ID)

print("Full Name:", First_name + " " + Second_name)
print("Username:",username)
print("Username Length :",len(username))

