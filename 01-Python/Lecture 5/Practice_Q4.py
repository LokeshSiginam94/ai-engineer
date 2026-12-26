# Accept a password from the user.
# • Count uppercase letters.
# • Count lowercase letters.
# • Count numerical digits.
# • Count special characters.
# • Display "Strong Password" if it contains at least eight characters and one character from each category.
# Otherwise, display "Weak Password".
# Hint: String traversal, character comparisons, if-elif-else, len().

password = input("Enter your password: ")

uppercase = 0
lowercase = 0
digits = 0
special = 0

for char in password:
    if char.isupper():
        uppercase += 1
    elif char.islower():
        lowercase += 1
    elif char.isdigit():
        digits += 1
    elif not char.isspace():
        special += 1

# Display character counts
print("Uppercase Letters:", uppercase)
print("Lowercase Letters:", lowercase)
print("Numerical Digits:", digits)
print("Special Characters:", special)

# Check password strength
if (len(password) >= 8 and uppercase >= 1
        and lowercase >= 1 and digits >= 1
        and special >= 1):
    print("Strong Password")
else:
    print("Weak Password")