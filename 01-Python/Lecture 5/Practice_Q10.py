# Accept a non-negative integer n from the user.
# Using loops, calculate:
# • Sum of natural numbers from 1 to n.
# • Sum of squares from 1 to n.
# • Sum of cubes from 1 to n.
# • Factorial of n.
# Example input: 5

n = int(input("Enter a non-negative integer: "))

natural_sum = 0
square_sum = 0
cube_sum = 0
factorial = 1

if n < 0:
    print("Invalid input")
else:
    for i in range(1, n + 1):
        natural_sum += i
        square_sum += i ** 2
        cube_sum += i ** 3
        factorial *= i

    print("Sum of Natural Numbers:", natural_sum)
    print("Sum of Squares:", square_sum)
    print("Sum of Cubes:", cube_sum)
    print("Factorial:", factorial)