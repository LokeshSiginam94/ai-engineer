# Given the marks:
# marks = [78, 92, 65, 88, 95, 72, 84]
# Perform the following operations:
# • Preserve the original marks.
# • Arrange the marks in descending order.
# • Display the top three scores.
# • Display the bottom three scores.
# • Display the highest and lowest scores.
# • Display the unchanged original list.
# Hint: copy(), sort(reverse=True), indexing, slicing.

marks = [78, 92, 65, 88, 95, 72, 84]

original_marks=marks.copy()
marks.sort(reverse=True)
print("Top 3:", marks[:3])
print("Bottom 3:", marks[-3:])
print("Highest:",marks[0])
print("Lowest:",marks[-1])

print(original_marks)
print(marks)