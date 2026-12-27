# Q7. Mathematical Utility Class
# Create MathUtils with static methods is_even, is_prime, factorial
# and is_palindrome. Call them directly using the class name.

class MathUtils:
    @staticmethod
    def is_even(number):
        return number % 2 == 0

    @staticmethod
    def is_prime(number):
        return number >= 2 and all(number % d != 0 for d in range(2, int(number ** 0.5) + 1))

    @staticmethod
    def factorial(number):
        if number < 0:
            raise ValueError("Factorial requires a non-negative integer")
        result = 1
        for value in range(1, number + 1):
            result *= value
        return result

    @staticmethod
    def is_palindrome(number):
        digits = str(number)
        return digits == digits[::-1]

print("Is 24 even?", MathUtils.is_even(24))
print("Is 17 prime?", MathUtils.is_prime(17))
print("Factorial of 5:", MathUtils.factorial(5))
print("Is 121 palindrome?", MathUtils.is_palindrome(121))