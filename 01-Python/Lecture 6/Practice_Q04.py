# Q4. Custom List Display Function
# Create a function display_items(items, separator=" | ").
# Display all list elements on a single line using the given separator.
# Do not print an extra separator after the last element.
# skills = ["Python", "SQL", "Git", "Machine Learning"]
# Expected: Python | SQL | Git | Machine Learning
# Custom separator: Python -> SQL -> Git -> Machine Learning

def display_items(items, separator=" | "):
    # print inserts the separator only between elements.
    print(*items, sep=separator)

skills = ["Python", "SQL", "Git", "Machine Learning"]
display_items(skills)
display_items(skills, " -> ")