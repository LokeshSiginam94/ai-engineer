N = int(input("Enter a number: "))

if N > 0:
    print("Positive")
elif N < 0:
    print("Negative")
else:
    print("Zero")

if N % 2 == 0:
    print("Even")
else:
    print("Odd")

if N % 5 == 0:
    print("Multiple of 5")
else:
    print("Not a multiple of 5")