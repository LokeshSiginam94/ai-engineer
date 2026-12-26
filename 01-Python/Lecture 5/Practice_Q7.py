# The correct ATM PIN is 4321.
# • Allow the user a maximum of three attempts.
# • Stop the loop immediately when the correct PIN is entered.
# • Display the remaining attempts after each incorrect entry.
# • Display "Account locked" if all attempts fail.
# • Display "Access granted" for a successful attempt.

correct_pin = 4321

for attempt in range(1, 4):
    pin = int(input("Enter your ATM PIN: "))

    if pin == correct_pin:
        print("Access granted")
        break
    else:
        print("Incorrect PIN")
        print("Remaining attempts:", 3 - attempt)
else:
    print("Account locked")