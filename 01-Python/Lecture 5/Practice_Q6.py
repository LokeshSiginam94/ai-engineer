# Accept an integer greater than 1 from the user.
# • Check whether the number is divisible by any number between 2 and n-1.
# • Stop checking immediately if a divisor is found.
# • Use the loop's else block to identify prime numbers

n = int(input("Enter an integer greater than 1: "))

if n <= 1:
    print("Invalid input")
else:
    for i in range(2, n):
        if n % i == 0:
            print("Not a Prime Number")
            break
    else:
        print("Prime Number")