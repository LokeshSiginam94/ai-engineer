# Accept a starting number and an ending number from the user.
# • Display all numbers divisible by both 3 and 5 within the given range.
# • Calculate their total count.
# • Calculate their sum.
# • Display those numbers in reverse order.
# Example input: 1, 50

start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

numbers = []
count = 0
total = 0

for i in range(start, end + 1):
    if i % 3 == 0 and i % 5 == 0:
        numbers.append(i)
        count += 1
        total += i

print("Divisible by both 3 and 5:", numbers)
print("Total Count:", count)
print("Sum:", total)
print("Reverse Order:", numbers[::-1])