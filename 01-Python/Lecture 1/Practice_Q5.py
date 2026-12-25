# Initial balance
balance = 10000
print("Initial Balance:", balance)

# Deposit
deposit = 5000
balance_after_deposit = balance + deposit
print("Balance After Deposit:", balance_after_deposit)

# Withdrawal
withdraw = 2500
balance_after_withdraw = balance_after_deposit - withdraw
print("Balance After Withdrawal:", balance_after_withdraw)

# Calculate and add 5% interest
interest = 5 / 100
interest_amount = balance_after_withdraw * interest
balance_after_interest = balance_after_withdraw + interest_amount
print("Balance After Interest:", balance_after_interest)

# Deduct maintenance charges
charges = 100
final_balance = balance_after_interest - charges
print("Final Available Balance:", final_balance)