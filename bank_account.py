from itertools import combinations
import twit


class Account:

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        return f"{amount} deposited, balance: {self.balance}"

    def withdrawal(self, amount):
        if amount > self.balance:
            return "Funds not available!!"
        else:
            self.balance -= amount
            return f"{amount} withdrawn, balance: {self.balance}"

    def __str__(self):
        return f"Account name: {self.owner}\nAccount balance: {self.balance}"


b = Account("Abdul", 100)
print(b.withdrawal(200))
print(b)
