import random
import string
from err import InsufficientFundsError


class Transaction:
    def __init__(self):
        self.logs = []

    def log(self, action):
        self.logs.append(action)
        print(f"[LOG]: {action}")


class BankAccount:
    def __init__(self, balance, owner, logger):
        self.__balance = balance
        self.owner = owner
        self.logger = logger
        self.account_number = random.choice("123456789") + "".join(
            random.choices(string.digits, k=9)
        )

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        self.__balance += amount
        self.logger.log(
            f"{self.owner} deposited ${amount}. Current balance: ${self.__balance}"
        )

    def withdraw(self, amount):
        if amount > self.__balance:
            raise InsufficientFundsError("Insufficient Balance")
        self.__balance -= amount
        self.logger.log(
            f"{self.owner} withrew ${amount}. Current balance: ${self.__balance}"
        )
