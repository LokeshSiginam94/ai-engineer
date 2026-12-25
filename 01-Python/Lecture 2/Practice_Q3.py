# Accept a 10-digit mobile number as a string.
#  Hide the first six digits and display only the last four digits.

mobile_number=input("Enter your Mobile Number:")

mask = "X" * 6 + mobile_number[-4:]
print("Masked Mobile Number:",mask)