
import sqlite3
from datetime import datetime
from enum import Enum


# -------------------------------
# 1. Custom Exceptions
# -------------------------------

class BankException(Exception):
    pass


class InsufficientFundsError(BankException):
    pass


class InvalidAmountError(BankException):
    pass


class AccountNotFoundError(BankException):
    pass


class DatabaseOperationError(BankException):
    pass


# -------------------------------
# 2. Transaction Type
# -------------------------------

class TransactionType(Enum):
    DEPOSIT = "DEPOSIT"
    WITHDRAWAL = "WITHDRAWAL"


# -------------------------------
# 3. Database Connection
# -------------------------------

class Database:

    def __init__(self, database_name="bank.db"):
        self.database_name = database_name
        self.create_table()

    def connect(self):
        try:
            return sqlite3.connect(self.database_name)
        except sqlite3.Error as error:
            raise DatabaseOperationError(
                f"Database connection failed: {error}"
            )

    def create_table(self):
        try:
            with self.connect() as connection:
                connection.execute("""
                    CREATE TABLE IF NOT EXISTS transactions (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        account_number TEXT NOT NULL,
                        transaction_type TEXT NOT NULL,
                        amount REAL NOT NULL,
                        transaction_date TEXT NOT NULL
                    )
                """)
        except sqlite3.Error as error:
            raise DatabaseOperationError(
                f"Table creation failed: {error}"
            )

    def save_transaction(self, transaction):
        try:
            with self.connect() as connection:
                connection.execute("""
                    INSERT INTO transactions
                    (account_number, transaction_type, amount,
                     transaction_date)
                    VALUES (?, ?, ?, ?)
                """, (
                    transaction.account_number,
                    transaction.transaction_type.value,
                    transaction.amount,
                    transaction.transaction_date
                ))
        except sqlite3.Error as error:
            raise DatabaseOperationError(
                f"Saving transaction failed: {error}"
            )

    def show_transactions(self, account_number):
        try:
            with self.connect() as connection:
                cursor = connection.execute("""
                    SELECT * FROM transactions
                    WHERE account_number = ?
                    ORDER BY id
                """, (account_number,))

                return cursor.fetchall()

        except sqlite3.Error as error:
            raise DatabaseOperationError(
                f"Fetching transactions failed: {error}"
            )


# -------------------------------
# 4. Transaction Class
# -------------------------------

class Transaction:

    def __init__(self, account_number, transaction_type, amount):
        self.account_number = account_number
        self.transaction_type = transaction_type
        self.amount = amount
        self.transaction_date = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )


# -------------------------------
# 5. Account Class
# -------------------------------

class Account:

    def __init__(self, account_number, balance, database):
        self.account_number = account_number
        self.balance = balance
        self.database = database

    def deposit(self, amount):

        if amount <= 0:
            raise InvalidAmountError(
                "Deposit amount must be greater than zero."
            )

        transaction = Transaction(
            self.account_number,
            TransactionType.DEPOSIT,
            amount
        )

        self.database.save_transaction(transaction)
        self.balance += amount

        print("Deposit successful!")

    def withdraw(self, amount):

        if amount <= 0:
            raise InvalidAmountError(
                "Withdrawal amount must be greater than zero."
            )

        if amount > self.balance:
            raise InsufficientFundsError(
                "Insufficient balance!"
            )

        transaction = Transaction(
            self.account_number,
            TransactionType.WITHDRAWAL,
            amount
        )

        self.database.save_transaction(transaction)
        self.balance -= amount

        print("Withdrawal successful!")

    def check_balance(self):
        print(f"Current Balance: ₹{self.balance:.2f}")


# -------------------------------
# 6. Bank Service Class
# -------------------------------

class BankService:

    def __init__(self):
        self.database = Database()

        self.accounts = {
            "1001": Account("1001", 5000, self.database),
            "1002": Account("1002", 3000, self.database)
        }

    def get_account(self, account_number):

        if account_number not in self.accounts:
            raise AccountNotFoundError(
                "Account does not exist!"
            )

        return self.accounts[account_number]

    def run(self):

        while True:

            print("\n===== BANK TRANSACTION SERVICE =====")
            print("1. Deposit")
            print("2. Withdraw")
            print("3. Check Balance")
            print("4. View Transactions")
            print("5. Exit")

            choice = input("Enter your choice: ")

            try:

                if choice == "1":

                    account_number = input("Enter account number: ")
                    amount = float(input("Enter deposit amount: "))

                    account = self.get_account(account_number)
                    account.deposit(amount)

                elif choice == "2":

                    account_number = input("Enter account number: ")
                    amount = float(input("Enter withdrawal amount: "))

                    account = self.get_account(account_number)
                    account.withdraw(amount)

                elif choice == "3":

                    account_number = input("Enter account number: ")

                    account = self.get_account(account_number)
                    account.check_balance()

                elif choice == "4":

                    account_number = input("Enter account number: ")

                    self.get_account(account_number)

                    transactions = self.database.show_transactions(
                        account_number
                    )

                    if transactions:
                        print("\nTransaction History:")
                        for transaction in transactions:
                            print(transaction)
                    else:
                        print("No transactions found.")

                elif choice == "5":

                    print("Thank you for using our Bank Service!")
                    break

                else:
                    print("Invalid choice. Please try again.")

            except ValueError:
                print("Error: Please enter a valid number.")

            except BankException as error:
                print("Error:", error)

            except Exception as error:
                print("Unexpected error:", error)


# -------------------------------
# 7. Main Program
# -------------------------------

if __name__ == "__main__":

    try:
        bank = BankService()
        bank.run()

    except DatabaseOperationError as error:
        print("Database Error:", error)

