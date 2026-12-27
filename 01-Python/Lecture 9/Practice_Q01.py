# Q1. Secure Bank Account System
# Create a class named BankAccount with public account holder name and number,
# and private balance and PIN. Create deposit(amount), withdraw(amount, pin),
# __validate_pin(pin), and get_balance(pin). Withdrawal requires a correct PIN
# and sufficient balance; balance is displayed only after PIN verification.
# Test with balance 10000, PIN 1234, deposit 5000 and withdrawal 3000.
# Also test an incorrect PIN and direct access to the private balance.

class BankAccount:
    def __init__(self, holder, number, balance, pin):
        self.holder = holder
        self.number = number
        self.__balance = balance
        self.__pin = pin

    # Double underscores use name mangling, not strict access control.
    def __validate_pin(self, pin):
        return pin == self.__pin

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid amount.")
            return
        self.__balance += amount
        print("Deposit successful.")

    def withdraw(self, amount, pin):
        if not self.__validate_pin(pin) or amount <= 0 or amount > self.__balance:
            print("Withdrawal failed.")
            return
        self.__balance -= amount
        print("Withdrawal successful.")

    def get_balance(self, pin):
        if self.__validate_pin(pin):
            print("Available balance:", self.__balance)
        else:
            print("Incorrect PIN.")

account = BankAccount("Rahul", "101", 10000, 1234)
account.deposit(5000)
account.withdraw(3000, 1234)
account.get_balance(1234)
account.get_balance(9999)
try:
    print(account.__balance)
except AttributeError:
    print("Direct access to __balance fails.")