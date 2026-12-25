# A student qualifies if their marks are above 90 or family income is below ₹2,00,000. 
# However, their attendance
# must be at least 80%.
# Print the final eligibility status.

marks=float(input("Enter the Marks:"))
income=int(input("Enter the Family Income:"))
attendance=float(input("Enter the attendance in %:"))

print("Eligibility Status:",(marks>90 or income<200000) and attendance>=80)