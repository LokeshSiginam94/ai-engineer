# Accept the account balance, PIN and withdrawal amount.
# Conditions:
# • Correct PIN is 1234.
# • Withdrawal amount must be positive.
# • Withdrawal amount must not exceed the balance.
# • Withdrawal amount must be a multiple of 100.
# If all conditions are satisfied, display the successful 
# withdrawal message and remaining balance. Otherwise,
# display the appropriate error message.

balance=float(input("enter the balance amount:"))
pin=int(input("enter the pin:"))
withdrawal_amount=int(input("enter the amount to withdraw:"))

if pin!=1234:
    print("Invalid Pin")
elif withdrawal_amount<=0:
    print("Invalid Amount")
elif balance<withdrawal_amount:
    print("Exceeds Balance")
elif withdrawal_amount%100!=0:
    print("enter valid amount")
else:
    print("Withdraw successful")
    print("Remaining balance", balance-withdrawal_amount)