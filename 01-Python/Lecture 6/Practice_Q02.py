# Q2. Student Performance Analyzer
# Create two functions:
# calculate_average(marks) - returns the average marks.
# calculate_grade(average) - returns the corresponding grade.
# Grading rules: A (90 and above), B (75 to below 90),
# C (60 to below 75), D (40 to below 60), Fail (below 40).
# Pass the result of the first function to the second function.
# Example input: [85, 90, 78, 92, 80]
# Expected output: Average: 85.0, Grade: B

def calculate_average(marks):
    return sum(marks) / len(marks)

def calculate_grade(average):
    # Compare from the highest threshold down.
    if average >= 90:
        return "A"
    if average >= 75:
        return "B"
    if average >= 60:
        return "C"
    if average >= 40:
        return "D"
    return "Fail"

marks = [85, 90, 78, 92, 80]
average = calculate_average(marks)
print("Average:", average)
print("Grade:", calculate_grade(average))