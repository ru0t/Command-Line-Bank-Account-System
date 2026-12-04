import random
import string
import json
from src.err import InsufficientFundsError


class Transaction:
    def __init__(self):
        self.logs = []

    def log(self, action):
        self.logs.append(action)
        print(f"[LOG]: {action}")


class BankAccount:
    filename = "accounts.json"

    def __init__(self, balance, owner, logger, account_number=None):
        self.owner = owner
        self.logger = logger

        saved_accounts = self._load_accounts()
        saved_account = next(
            (
                account
                for account in saved_accounts
                if isinstance(account, dict) and account.get("name") == owner
            ),
            None,
        )

        if account_number is not None:
            self.account_number = account_number
        elif saved_account is not None:
            self.account_number = saved_account["account_number"]
        else:
            self.account_number = self._generate_account_number(saved_accounts)

        if saved_account is not None:
            self.__balance = saved_account.get("balance", balance)
        else:
            self.__balance = balance

    @classmethod
    def _load_accounts(cls):
        try:
            with open(cls.filename, "r") as f:
                data = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []
        return data if isinstance(data, list) else []

    @classmethod
    def _generate_account_number(cls, saved_accounts):
        used_numbers = {
            account.get("account_number")
            for account in saved_accounts
            if isinstance(account, dict)
        }
        while True:
            number = random.choice("123456789") + "".join(
                random.choices(string.digits, k=9)
            )
            if number not in used_numbers:
                return number

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        self.__balance += amount
        self.logger.log(
            f"{self.owner} deposited ${amount}. Current balance: ${self.__balance}"
        )
        self.save_to_json()

    def withdraw(self, amount):
        if amount > self.__balance:
            raise InsufficientFundsError("Insufficient Balance")
        self.__balance -= amount
        self.logger.log(
            f"{self.owner} withdrew ${amount}. Current balance: ${self.__balance}"
        )
        self.save_to_json()

    def to_dict(self):
        return {
            "name": self.owner,
            "account_number": self.account_number,
            "balance": self.__balance,
        }

    def save_to_json(self):
        data = self._load_accounts()
        account = self.to_dict()

        updated = False
        cleaned_data = []
        for saved_account in data:
            if not isinstance(saved_account, dict):
                cleaned_data.append(saved_account)
                continue

            same_account = saved_account.get("account_number") == self.account_number
            same_owner = saved_account.get("name") == self.owner

            if same_account:
                cleaned_data.append(account)
                updated = True
            elif same_owner:
                continue
            else:
                cleaned_data.append(saved_account)

        if not updated:
            cleaned_data.append(account)

        with open(BankAccount.filename, "w") as f:
            json.dump(cleaned_data, f, indent=4)
