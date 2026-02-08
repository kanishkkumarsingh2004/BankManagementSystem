import pandas as pd
import numpy as np
from datetime import datetime
import os

ACCOUNTS_FILE = 'accounts.csv'
TRANSACTIONS_FILE = 'transactions.csv'

def get_data():
    # Initialize accounts DataFrame
    if os.path.exists(ACCOUNTS_FILE):
        accounts_df = pd.read_csv(ACCOUNTS_FILE)
    else:
        accounts_df = pd.DataFrame(columns=['id', 'name', 'account_number', 'balance', 'created_at'])
        accounts_df.to_csv(ACCOUNTS_FILE, index=False)
    
    # Initialize transactions DataFrame
    if os.path.exists(TRANSACTIONS_FILE):
        transactions_df = pd.read_csv(TRANSACTIONS_FILE)
    else:
        transactions_df = pd.DataFrame(columns=['account_id', 'type', 'amount', 'timestamp'])
        transactions_df.to_csv(TRANSACTIONS_FILE, index=False)
    
    return accounts_df

data = get_data()

class BankManagementSystem:
    def __init__(self, data) -> None:
        self.data = data
        self.accounts = pd.read_csv(ACCOUNTS_FILE)
        self.transactions = pd.read_csv(TRANSACTIONS_FILE)
        self.options = {
            '1': self.create_account,
            '2': self.deposit,
            '3': self.withdraw,
            '4': self.get_balance,
            '5': self.get_transaction_history
        }

    def generate_account_id(self):
        if self.accounts.empty:
            return 1
        return self.accounts['id'].max() + 1

    def generate_account_number(self, length=12):
        return ''.join(str(np.random.randint(0, 9)) for _ in range(length))

    def _save_accounts(self):
        self.accounts.to_csv(ACCOUNTS_FILE, index=False)

    def _save_transactions(self):
        self.transactions.to_csv(TRANSACTIONS_FILE, index=False)

    def create_account(self, name=None, initial_balance=0):
        if name is None:
            name = input("Enter account holder's name: ")
            initial_balance = float(input("Enter initial balance: "))
                
        new_id = self.generate_account_id()
        new_account = self.generate_account_number()
        
        # Ensure account number is unique
        while new_account in self.accounts['account_number'].values:
            new_account = self.generate_account_number()

        created_at = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        new_account_data = {
            'id': new_id,
            'name': name,
            'account_number': new_account,
            'balance': initial_balance,
            'created_at': created_at
        }
        
        self.accounts = pd.concat([self.accounts, pd.DataFrame([new_account_data])], ignore_index=True)
        self._save_accounts()
        
        return new_account_data

    def deposit(self, account_number=None, amount=None):
        if account_number is None:
            account_number = input("Enter account number: ")
        if amount is None:
            amount = float(input("Enter deposit amount: "))
        
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        
        # Find account
        account_index = self.accounts.index[self.accounts['account_number'] == account_number]
        if len(account_index) == 0:
            raise ValueError("Account not found")
        
        # Update balance
        self.accounts.at[account_index[0], 'balance'] += amount
        self._save_accounts()
        
        # Record transaction
        self._record_transaction(account_number, 'deposit', amount)
        
        # Return updated account
        return self.accounts.loc[account_index[0]].to_dict()

    def withdraw(self, account_number=None, amount=None):
        if account_number is None:
            account_number = input("Enter account number: ")
        if amount is None:
            amount = float(input("Enter withdrawal amount: "))
            
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
            
        # Find account
        account_index = self.accounts.index[self.accounts['account_number'] == account_number]
        if len(account_index) == 0:
            raise ValueError("Account not found")
            
        current_balance = self.accounts.at[account_index[0], 'balance']
        if current_balance < amount:
            raise ValueError("Insufficient funds")
            
        # Update balance
        self.accounts.at[account_index[0], 'balance'] -= amount
        self._save_accounts()
        
        # Record transaction
        self._record_transaction(account_number, 'withdrawal', amount)
        
        # Return updated account
        return self.accounts.loc[account_index[0]].to_dict()

    def get_balance(self, account_number=None):
        if account_number is None:
            account_number = input("Enter account number: ")
        account = self.accounts[self.accounts['account_number'] == account_number]
        if account.empty:
            print(f"Error: Account with number {account_number} not found. Please check the account number or create a new account.")
            return
        return account.iloc[0]['balance']

    def _record_transaction(self, account_id, transaction_type, amount):
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        new_transaction = {
            'account_id': account_id,
            'type': transaction_type,
            'amount': amount,
            'timestamp': timestamp
        }
        self.transactions = pd.concat([self.transactions, pd.DataFrame([new_transaction])], ignore_index=True)
        self._save_transactions()

    def get_transaction_history(self, account_number=None):
        if account_number is None:
            account_number = input("Enter account number: ")
        return self.transactions[self.transactions['account_id'] == account_number]

    def display_menu(self):
        print("\nBank Management System")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Check Balance")
        print("5. View Transaction History")
        print("6. Exit")

    def run(self):
        while True:
            self.display_menu()
            choice = input("Enter your choice: ")
            if choice == '6':
                break
            if choice in self.options:
                try:
                    result = self.options[choice]()
                    print("Operation successful:", result)
                except ValueError as e:
                    print("Error:", str(e))
            else:
                print("Invalid choice. Please try again.")

# Initialize the bank system
bank1 = BankManagementSystem(data)

# Run the interactive system
bank1.run()