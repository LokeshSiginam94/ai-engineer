# Accept a positive integer n from the user. Using a while loop:
# • Find all even and odd numbers from 1 to n.
# • Count the even and odd numbers separately.
# • Calculate the sum of even and odd numbers separately.
# • Display the final results.

n = int(input("Enter a positive integer: "))

i = 1
even_numbers = []
odd_numbers = []
even_count = 0
odd_count = 0
even_sum = 0
odd_sum = 0

while i <= n:
    if i % 2 == 0:
        even_numbers.append(i)
        even_count += 1
        even_sum += i
    else:
        odd_numbers.append(i)
        odd_count += 1
        odd_sum += i

    i += 1

# Display all six results
print("Even Numbers:", even_numbers)
print("Odd Numbers:", odd_numbers)
print("Even Count:", even_count)
print("Odd Count:", odd_count)
print("Even Sum:", even_sum)
print("Odd Sum:", odd_sum)