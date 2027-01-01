class BankAccount:
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposited:", amount)
        else:
            print("Invalid deposit amount")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount")
        elif amount <= self.balance:
            self.balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance")

b1 = BankAccount(12345, 5000)

print("Account Number:", b1.account_number)
print("Initial Balance:", b1.balance)

b1.deposit(2000)
b1.withdraw(1000)

print("Final Balance:", b1.balance)