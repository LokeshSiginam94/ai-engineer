# Accept an email address from the user and 
# perform the following operations:
# • Check whether it ends with @gmail.com.
# • Count the occurrences of @.
# • Find the index of @.
# • Extract the username before @.
# Example:
# Input: lokesh@gmail.com
# Gmail address: True
# @ count: 1
# @ position: 6
# Username: lokesh
# Hint: endswith(), count(), find(), slicing.

email = input("Enter your email address: ")

position = email.find("@")

print("username:", email[0:position])
print("ending:",email.endswith("@gmail.com"))
print("count:",email.count("@"))
print("index:",email.index("@"))

