# Q5. AI Dataset Cleaning Function
# Create a function clean_dataset(data).
# data = [25, -10, 45, None, 78, -5, 92, 0]
# Remove negative values and None. Keep zero and positive values.
# Return the cleaned list.
# Create another function calculate_average(data) to calculate its average.
# Handle an empty cleaned list without division by zero.
# Expected: [25, 45, 78, 92, 0]; valid entries: 5; average: 48.0

def clean_dataset(data):
    cleaned = []
    for value in data:
        if value is not None and value >= 0:
            cleaned.append(value)
    return cleaned

def calculate_average(data):
    # An empty dataset has no average.
    if not data:
        return None
    return sum(data) / len(data)

data = [25, -10, 45, None, 78, -5, 92, 0]
cleaned = clean_dataset(data)
print("Cleaned dataset:", cleaned)
print("Valid entries:", len(cleaned))
print("Average:", calculate_average(cleaned))