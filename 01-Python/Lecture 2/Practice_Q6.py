# Given the following string:
# python is easy and python is powerful
# Perform the following operations:
# • Capitalize the sentence.
# • Count how many times python appears.
# • Find the first occurrence of powerful.
# • Replace python with Java.
# • Display both the original and modified strings.
# Hint: capitalize(), count(), find(), replace(), string immutability

string="python is easy and python is powerful"
str1=string
print(str1.capitalize())
print(str1.count("python"))
print(str1.find("powerful"))
str1 = str1.replace("python", "Java")

print(string)
print(str1)