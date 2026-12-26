# marks = [78, 92, 45, 88, 32, 67, 95, 29]
# Using a for loop:
# • Calculate total and average marks.
# • Find the highest and lowest marks.
# • Count passed and failed students (passing marks: 40).
# • Store passed students' marks in a separate list.
# Do not use sum(), max() or min().
# Hint: for, comparison operators, counters, append()

marks = [78, 92, 45, 88, 32, 67, 95, 29]

total = 0
highest = marks[0]
lowest = marks[0]
passed_count = 0
failed_count = 0
passed_marks = []

for mark in marks:
    total += mark

    if mark > highest:
        highest = mark

    if mark < lowest:
        lowest = mark

    if mark >= 40:
        passed_count += 1
        passed_marks.append(mark)
    else:
        failed_count += 1

average = total / len(marks)

print("Total Marks:", total)
print("Average Marks:", average)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)
print("Passed Students:", passed_count)
print("Failed Students:", failed_count)
print("Passed Marks:", passed_marks)