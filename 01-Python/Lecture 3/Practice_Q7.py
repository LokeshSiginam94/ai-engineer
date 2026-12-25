attendance = ("P", "A", "P", "P", "A", "P", "P")

totalworkingdays = len(attendance)
totalp = attendance.count("P")
totala = attendance.count("A")

percentage = (totalp / totalworkingdays) * 100

print("Total Working Days:", totalworkingdays)
print("Number of Present Days:", totalp)
print("Number of Absent Days:", totala)
print("Attendance Percentage:", round(percentage, 2), "%")

if "A" in attendance:
    print("First Absent Day:", attendance.index("A") + 1)
else:
    print("No Absent Days")

if percentage >= 75:
    print("Eligibility: Eligible")
else:
    print("Eligibility: Not Eligible")