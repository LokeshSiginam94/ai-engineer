N = int(input("Enter a number: "))

last_digit = abs(N) % 10
square = last_digit ** 2

print("Last Digit:", last_digit)
print("Square:", square)

if last_digit % 2 == 0:
    print("Parity: Even")
else:
    print("Parity: Odd")