# Q5. Student Performance Analyzer
# Create a class named Student that accepts a student name, roll number and a list of five subject marks.
# Create methods get_total(), get_average(), get_grade(), get_result() and display_details().
# get_result() returns Fail if any mark is below 35; otherwise Pass.
# Grades by average: 90+ A+, 75 to below 90 A, 60 to below 75 B,
# 35 to below 60 C, below 35 F. display_details() displays the complete report.

class Student:
    def __init__(self, name, roll_number, marks):
        self.name = name
        self.roll_number = roll_number
        self.marks = marks

    def get_total(self):
        return sum(self.marks)

    def get_average(self):
        return self.get_total() / len(self.marks)

    def get_grade(self):
        average = self.get_average()
        # Test the grade boundaries from highest to lowest.
        return "A+" if average >= 90 else "A" if average >= 75 else "B" if average >= 60 else "C" if average >= 35 else "F"

    def get_result(self):
        return "Fail" if any(mark < 35 for mark in self.marks) else "Pass"

    def display_details(self):
        print("Name:", self.name, "Roll number:", self.roll_number)
        print("Marks:", self.marks, "Total:", self.get_total())
        print("Average:", self.get_average(), "Grade:", self.get_grade())
        print("Result:", self.get_result())

student = Student("Asha", 101, [90, 85, 78, 92, 88])
student.display_details()