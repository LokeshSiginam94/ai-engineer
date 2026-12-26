# data = [25, -10, 0, 45, None, 78, -5, 0, 92]
# Process the dataset using a loop.
# • Skip negative values and None using continue.
# • Use pass as a placeholder for future zero-value processing, leaving zeros unchanged.
# • Store all valid values, including zeros, in a new list.
# • Calculate the number of rejected values.
# • Calculate the average of valid values.

data = [25, -10, 0, 45, None, 78, -5, 0, 92]

valid_data = []
rejected_count = 0
total = 0

for value in data:
    if value is None or value < 0:
        rejected_count += 1
        continue

    if value == 0:
        pass

    valid_data.append(value)
    total += value

if len(valid_data) > 0:
    average = total / len(valid_data)
else:
    average = 0

print("Original Data:", data)
print("Valid Data:", valid_data)
print("Rejected Values:", rejected_count)
print("Valid Values:", len(valid_data))
print("Average:", average)