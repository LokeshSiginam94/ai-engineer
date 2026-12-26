# Accept a positive integer from the user.
# • Reverse the number.
# • Count the total number of digits.
# • Calculate the sum of its digits.
# • Check whether the original number is a palindrome.
# Example input: 12321

n = int(input("Enter a positive integer: "))

original = n
reverse = 0
count = 0
digit_sum = 0

while n > 0:
    digit = n % 10

    reverse = reverse * 10 + digit
    count += 1
    digit_sum += digit

    n = n // 10

print("Original Number:", original)
print("Reversed Number:", reverse)
print("Total Digits:", count)
print("Sum of Digits:", digit_sum)

if original == reverse:
    print("Palindrome Number")
else:
    print("Not a Palindrome Number")
