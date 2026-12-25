# Given the following list:
# numbers = [45, 89, 23, 89, 67, 89]
# Find the second-largest distinct number without using loops,
# sets or max().
# Your program should also handle cases where 
# the list contains only one distinct value.
# Example:
# Input: [45, 89, 23, 89, 67, 89]
# Output: 67
# Input: [50, 50, 50]
# Output: No second-largest distinct number

numbers = [45, 89, 23, 89, 67, 89]
numbers.sort(reverse=True)
largest = numbers[0]
count = numbers.count(largest)

if count == len(numbers):
    print("No second-largest distinct number")
else:
    print(numbers[count])
        