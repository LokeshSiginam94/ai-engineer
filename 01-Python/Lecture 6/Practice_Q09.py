# Q9. Recursive Digit Analyzer
# Create two recursive functions: sum_digits(n) returns the sum of all
# digits; count_digits(n) returns the total number of digits.
# Do not use loops or convert the number into a string. Assume positive integer.
# Example input: 58324. Expected: Sum of digits: 22; Total digits: 5

# Peel off one digit at a time using % and //.
def sum_digits(n):
    if n == 0:
        return 0
    return n % 10 + sum_digits(n // 10)

def count_digits(n):
    if n < 10:
        return 1
    return 1 + count_digits(n // 10)

number = 58324
print("Sum of digits:", sum_digits(number))
print("Total digits:", count_digits(number))