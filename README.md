# Bank Management System

A simple yet functional bank management system implemented in Python using pandas for data management and numpy for random number generation. This system provides basic banking operations through an interactive command-line interface.

## Features

- **Account Creation**: Create new bank accounts with account holder information and initial balance
- **Deposit**: Add funds to existing accounts
- **Withdrawal**: Withdraw funds from existing accounts with balance validation
- **Balance Inquiry**: Check account balance
- **Transaction History**: View complete transaction history for any account
- **Data Persistence**: Accounts and transactions are saved to CSV files for persistent storage

## Requirements

The system requires the following Python libraries:

```
numpy==2.4.2
pandas==3.0.0
python-dateutil==2.9.0.post0
six==1.17.0
```

Install dependencies using:
```bash
pip install -r requirements.txt
```

## File Structure

```
BankManagementSystem/
├── BankManagementSystem.py    # Main application file
├── requirements.txt           # Dependencies
├── accounts.csv              # Accounts data (created automatically)
└── transactions.csv          # Transactions data (created automatically)
```

## Classes and Methods

### BankManagementSystem Class

The main class that encapsulates all banking operations.

#### `__init__(self, data)`

Initializes the bank management system with data from CSV files.

**Parameters:**
- `data`: Accounts DataFrame (unused in current implementation)

#### `generate_account_id()`

Generates a unique account ID. Returns 1 if no accounts exist, otherwise the maximum existing ID + 1.

#### `generate_account_number(length=12)`

Generates a random account number with the specified length (default: 12 digits).

**Parameters:**
- `length`: Length of the account number to generate

#### `create_account(name=None, initial_balance=0)`

Creates a new bank account. If parameters are not provided, prompts the user for input.

**Parameters:**
- `name`: Account holder's name (optional)
- `initial_balance`: Initial account balance (optional, default: 0)

**Returns:**
- Dictionary with new account details

#### `deposit(account_number=None, amount=None)`

Deposits funds into an existing account. If parameters are not provided, prompts the user for input.

**Parameters:**
- `account_number`: Account number to deposit to (optional)
- `amount`: Amount to deposit (optional)

**Returns:**
- Dictionary with updated account details

**Raises:**
- `ValueError`: If deposit amount is not positive or account is not found

#### `withdraw(account_number=None, amount=None)`

Withdraws funds from an existing account. If parameters are not provided, prompts the user for input.

**Parameters:**
- `account_number`: Account number to withdraw from (optional)
- `amount`: Amount to withdraw (optional)

**Returns:**
- Dictionary with updated account details

**Raises:**
- `ValueError`: If withdrawal amount is not positive, account is not found, or insufficient funds

#### `get_balance(account_number=None)`

Retrieves the balance of an existing account. If parameter is not provided, prompts the user for input.

**Parameters:**
- `account_number`: Account number to check (optional)

**Returns:**
- Account balance as float

#### `_record_transaction(account_id, transaction_type, amount)`

Records a transaction in the transaction history.

**Parameters:**
- `account_id`: Account number involved in the transaction
- `transaction_type`: Type of transaction (deposit/withdrawal)
- `amount`: Transaction amount

#### `get_transaction_history(account_number=None)`

Retrieves the transaction history for an account. If parameter is not provided, prompts the user for input.

**Parameters:**
- `account_number`: Account number to retrieve history for (optional)

**Returns:**
- pandas DataFrame with transaction history

#### `display_menu()`

Displays the interactive menu options to the user.

#### `run()`

Starts the interactive bank management system.

## Data Management

The system uses CSV files for data storage:

- `accounts.csv`: Stores account information with columns:
  - `id`: Unique account identifier
  - `name`: Account holder's name
  - `account_number`: 12-digit account number
  - `balance`: Current account balance
  - `created_at`: Account creation timestamp

- `transactions.csv`: Stores transaction records with columns:
  - `account_id`: Account number associated with the transaction
  - `type`: Transaction type (deposit/withdrawal)
  - `amount`: Transaction amount
  - `timestamp`: Transaction timestamp

## Usage

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the application:
   ```bash
   python BankManagementSystem.py
   ```

3. Select an option from the menu:
   ```
   Bank Management System
   1. Create Account
   2. Deposit
   3. Withdraw
   4. Check Balance
   5. View Transaction History
   6. Exit
   ```

## Example Workflow

```
Bank Management System
1. Create Account
2. Deposit
3. Withdraw
4. Check Balance
5. View Transaction History
6. Exit
Enter your choice: 1
Enter account holder's name: John Doe
Enter initial balance: 1000
Operation successful: {'id': 1, 'name': 'John Doe', 'account_number': '123456789012', 'balance': 1000.0, 'created_at': '2024-01-01 10:00:00'}

Bank Management System
1. Create Account
2. Deposit
3. Withdraw
4. Check Balance
5. View Transaction History
6. Exit
Enter your choice: 2
Enter account number: 123456789012
Enter deposit amount: 500
Operation successful: {'id': 1, 'name': 'John Doe', 'account_number': '123456789012', 'balance': 1500.0, 'created_at': '2024-01-01 10:00:00'}

Bank Management System
1. Create Account
2. Deposit
3. Withdraw
4. Check Balance
5. View Transaction History
6. Exit
Enter your choice: 4
Enter account number: 123456789012
1500.0
```

## Limitations and Future Improvements

- Currently, there's no user authentication or security
- No support for transferring funds between accounts
- No account types (savings, current, etc.)
- Transactions are only recorded for deposits and withdrawals
- No interest calculation or fees

## License

This software is provided under an open source license.
