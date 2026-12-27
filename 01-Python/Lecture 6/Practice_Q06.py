# Q6. Prime Number Range Finder
# Create a function is_prime(number) that returns True if the number is
# prime; otherwise, it returns False.
# Create find_primes(start, end) using is_prime() to find all prime
# numbers within the inclusive range.
# Example input: 10, 30
# Expected: Prime numbers: [11, 13, 17, 19, 23, 29]
# Total prime numbers: 6

def is_prime(number):
    if number < 2:
        return False
    # Test possible divisors.
    for divisor in range(2, number):
        if number % divisor == 0:
            return False
    return True

def find_primes(start, end):
    primes = []
    for number in range(start, end + 1):
        if is_prime(number):
            primes.append(number)
    return primes

primes = find_primes(10, 30)
print("Prime numbers:", primes)
print("Total prime numbers:", len(primes))