# Exception-Handling
# Bank Transaction Service with Exception Handling

## Project Description
This project is a simple Bank Transaction Service developed using Python and Object-Oriented Programming (OOP).

It allows users to deposit money, withdraw money, check account balance, and view transaction history. SQLite is used to store transaction records.

## Technologies Used
- Python
- Object-Oriented Programming (OOP)
- SQLite Database
- Exception Handling

## Features
1. Deposit money
2. Withdraw money
3. Check account balance
4. View transaction history
5. Handle invalid amounts
6. Handle insufficient balance
7. Handle database errors
8. Handle invalid account numbers

## Project Structure

```text
Bank_Transaction_Project/
│
├── main.py
├── bank.db
└── README.md
```

## Requirements
- Python 3.x
- SQLite (included with Python)

## How to Run

1. Download or clone the project.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

```bash
python main.py
```

5. Select an option from the menu.

## Sample Account Details

| Account Number | Initial Balance |
|---|---:|
| 1001 | 5000 |
| 1002 | 3000 |

## Exception Handling
The project handles:
- Invalid amount errors
- Insufficient funds errors
- Account not found errors
- Database operation errors
- Invalid input errors

## Database
SQLite automatically creates a database file named `bank.db` and stores transaction details in the `transactions` table.

## Conclusion
This project demonstrates Python OOP concepts, database connectivity, transaction management, and exception handling in a banking application.
