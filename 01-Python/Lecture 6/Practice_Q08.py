# Q8. Recursive Factorial Calculator
# Create a recursive function factorial(n). Use it to calculate the
# factorial of three different numbers. Handle zero and negatives correctly.
# Expected: factorial of 5: 120; 7: 5040; 0: 1; -3: Invalid input

def factorial(n):
    if n < 0:
        return "Invalid input"
    if n == 0:
        return 1
    return n * factorial(n - 1)

# Test the base case, positive numbers, and invalid input.
for number in (5, 7, 0, -3):
    print(f"factorial of {number}: {factorial(number)}")