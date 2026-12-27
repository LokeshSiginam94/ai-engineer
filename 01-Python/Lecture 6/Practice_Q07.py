# Q7. Recursive Number Pattern
# Create a recursive function number_pattern(n) that prints numbers from
# n to 1 and then from 1 back to n, without repeating 1.
# Example input: 5
# Expected output: 5 4 3 2 1 2 3 4 5
# Do not use loops.

def number_pattern(n):
    # Stop for non-positive input.
    if n < 1:
        return
    print(n, end=" ")
    if n > 1:
        number_pattern(n - 1)
        print(n, end=" ")

number_pattern(5)
print()