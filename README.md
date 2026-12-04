# Command-Line Bank Account System

A Python command-line bank account and transaction manager. It demonstrates private balance state, deposits and withdrawals, transaction logging, custom insufficient-funds validation, and JSON account persistence.

## Features

- Protected account balances stored in a private attribute
- Deposit and withdrawal operations
- Automatic transaction logging
- `InsufficientFundsError` for withdrawals exceeding the available balance
- Unique account numbers for each owner
- JSON persistence in `accounts.json`
- Automatic balance updates without creating duplicate owner records
- Existing account balances restored when an account is recreated

## Project Structure

```text
main.py             # Example account and transaction usage
src/bank.py         # BankAccount and Transaction implementations
src/err.py          # Custom insufficient-funds exception
accounts.json       # Persisted account data (created at runtime)
```

## Requirements

- Python 3.8 or newer

## Getting Started

Run the example from the project root:

```bash
python3 main.py
```

The example creates accounts, performs transactions, prints transaction logs, and saves the updated balances to `accounts.json`.

## Example

```python
from src.bank import BankAccount, Transaction

logger = Transaction()
account = BankAccount(200, "Alice Von", logger)

account.deposit(300)
account.withdraw(150)
account.save_to_json()

print(account.get_balance())
```

Example JSON record:

```json
[
    {
        "name": "Alice Von",
        "account_number": "8290743527",
        "balance": 350
    }
]
```

## Account Persistence

Transactions update `accounts.json` automatically. When an account owner already exists, the system reuses that owner's account number and replaces the saved record instead of appending or duplicating it.

## Contributors

### Project Owner and Maintainer — `ru0t`

- Designed and implemented the original command-line bank account concept
- Created the `BankAccount` and `Transaction` foundations
- Added the project entry point and example account usage
- Established the README project description and goals

### GitHub Copilot

- Refactored account logic into the `src/bank.py` and `src/err.py` modules
- Added JSON persistence and account serialization
- Implemented account-number reuse and duplicate-record prevention
- Connected deposits and withdrawals to automatic balance updates
- Added insufficient-funds handling and this project documentation

