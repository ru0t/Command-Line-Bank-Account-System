from src.bank import BankAccount, Transaction


def main():
    transaction_logger = Transaction()
    account1 = BankAccount(200, "Alice Von", transaction_logger)
    account1.deposit(300)
    account1.withdraw(150)

    account2 = BankAccount(1000, "John Doe", transaction_logger)
    account2.deposit(1200)


main()
