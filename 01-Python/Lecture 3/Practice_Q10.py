# Given the dataset:
# dataset = [25, 40, -1, 35, 25, 50, -1, 60]
# Here, -1 represents an invalid data entry.
# Perform the following operations:
# • Preserve the original dataset.
# • Count the invalid entries.
# • Calculate the percentage of invalid data.
# • Remove both invalid entries from the copied dataset.
# • Arrange the cleaned dataset in ascending order.
# • Display the three highest valid values.
# • Display "Poor Quality" if invalid data exceeds 20%; otherwise, 
# display "Good Quality".
# Expected output:
# Invalid entries: 2
# Invalid percentage: 25.0%
# Cleaned dataset: [25, 25, 35, 40, 50, 60]
# Top three values: [40, 50, 60]
# Dataset quality: Poor Quality
# Hint: copy(), count(), remove(), sort(), slicing, if-else

dataset = [25, 40, -1, 35, 25, 50, -1, 60]
list=dataset.copy()
total=len(dataset)
invalid_entries=list.count(-1)
invalid_percentage=(invalid_entries/total)*100
list.remove(-1)
list.remove(-1)
list.sort()
print("Invalid Entries:",invalid_entries)
print("invalid Percentage:",invalid_percentage)
print("Cleaned dataset:",list)
print("Top3 Values:",list[-3:])

if(invalid_percentage>20):
    print("Poor Quality")
else:
    print("Good Quality")