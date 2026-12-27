# Q10. Recursive List Analyzer
# Given numbers = [12, 7, 18, 5, 24, 9], create three recursive functions:
# print_list(numbers, index=0) prints all elements.
# sum_list(numbers, index=0) returns their sum.
# count_even(numbers, index=0) returns the number of even elements.
# Do not use loops or sum(). Expected: Elements: 12 7 18 5 24 9
# Total sum: 75; Even numbers count: 3

# Advance the index until it reaches the end of the list.
def print_list(numbers, index=0):
    if index < len(numbers):
        print(numbers[index], end=" ")
        print_list(numbers, index + 1)

def sum_list(numbers, index=0):
    if index == len(numbers):
        return 0
    return numbers[index] + sum_list(numbers, index + 1)

def count_even(numbers, index=0):
    if index == len(numbers):
        return 0
    if numbers[index] % 2 == 0:
        return 1 + count_even(numbers, index + 1)
    return count_even(numbers, index + 1)

numbers = [12, 7, 18, 5, 24, 9]
print("Elements:", end=" ")
print_list(numbers)
print()
print("Total sum:", sum_list(numbers))
print("Even numbers count:", count_even(numbers))