student = {"name": "Lokesh", "age": 21, "cgpa": 8.5}

print(student["name"])

student["cgpa"] = 9.0
student["college"] = "SRKIT"
student.pop("age")

print(student)

print(student.keys())
print(student.values())
print(student.items())

print(student.get("department"))