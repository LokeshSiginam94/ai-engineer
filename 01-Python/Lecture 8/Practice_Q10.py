# Q10. Banking Management System
# Create BankAccount with holder, number, balance and transaction history.
# Implement deposit, withdraw, transfer, get_balance and show_transactions.
# Reject non-positive amounts and withdrawals exceeding the balance.

class BankAccount:
    def __init__(self, holder, number, balance=0):
        self.holder = holder
        self.number = str(number)
        self.balance = balance
        self.history = []

    def deposit(self, amount):
        if amount <= 0:
            return False
        self.balance += amount
        self.history.append(("Deposit", amount))
        return True

    def withdraw(self, amount):
        if amount <= 0 or amount > self.balance:
            return False
        self.balance -= amount
        self.history.append(("Withdrawal", amount))
        return True

    def transfer(self, receiver, amount):
        if amount <= 0 or amount > self.balance or receiver is self:
            return False
        self.balance -= amount
        receiver.balance += amount
        self.history.append(("Transferred to " + receiver.holder, amount))
        receiver.history.append(("Transfer from " + self.number, amount))
        return True

    def get_balance(self):
        return self.balance

    def show_transactions(self):
        for transaction in self.history:
            print(f"{transaction[0]}: {transaction[1]}")

# Demonstrate valid and rejected operations.
rahul = BankAccount("Rahul", "101", 10000)
arjun = BankAccount("Arjun", "102", 5000)
print("Deposit successful." if rahul.deposit(2000) else "Deposit failed.")
print("Withdrawal successful." if rahul.withdraw(1500) else "Withdrawal failed.")
print("Transfer successful." if rahul.transfer(arjun, 3000) else "Transfer failed.")
print("Rahul's balance:", rahul.get_balance())
print("Arjun's balance:", arjun.get_balance())
rahul.show_transactions()