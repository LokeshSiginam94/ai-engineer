# Q9. AI Dataset File Cleaner
# Create dataset.txt containing: 25,-10,45,78,-5,92,0,16,33,84
# Read the comma-separated numbers, convert to integers and remove negatives.
# Count even and odd valid numbers, calculate their average and save
# the cleaned numbers to cleaned_dataset.txt.
# Expected: 10 total, 8 valid, 2 removed, 5 even, 3 odd, average 46.625.
# Cleaned file: 25,45,78,92,0,16,33,84
# Create the sample and read the comma-separated values.
with open("dataset.txt", "w") as file:
    file.write("25,-10,45,78,-5,92,0,16,33,84")
with open("dataset.txt", "r") as file:
    parts = file.read().split(",")
numbers = []
valid = []
# Convert each value and keep nonnegative integers.
for part in parts:
    number = int(part)
    numbers.append(number)
    if number >= 0:
        valid.append(number)
even = 0
for number in valid:
    if number % 2 == 0:
        even += 1
print("Total records:", len(numbers))
print("Valid records:", len(valid))
print("Removed records:", len(numbers) - len(valid))
print("Even numbers:", even)
print("Odd numbers:", len(valid) - even)
if valid:
    print("Average:", sum(valid) / len(valid))
# Convert back to strings for comma-separated output.
cleaned = []
for number in valid:
    cleaned.append(str(number))
with open("cleaned_dataset.txt", "w") as file:
    file.write(",".join(cleaned))