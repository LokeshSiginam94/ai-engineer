
# • Display the Python marks.
# • Update SQL marks to 88.
# • Add English marks as 80.
# • Calculate total marks and percentage (each subject is out of 100).
# Python Mastery – Coding Practice Workbook & Final Examination
# Page 15
# • Assign grade A if the percentage is at least 80; otherwise, 
# grade B.
# Hint: Nested key access, assignment, arithmetic operators, len().

student = {
 "name": "Rahul",
 "marks": {
 "Python": 85,
 "SQL": 78,
 "Maths": 92
 }
}
print(student["marks"]["Python"])

student["marks"]["SQL"] = 88
student["marks"]["English"] = 80

total = sum(student["marks"].values())
maximum_marks = len(student["marks"]) * 100
percentage = (total/maximum_marks)*100

if percentage >= 80:
    print("Grade A")
else:
    print("Grade B")
