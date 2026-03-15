# Banking System CLI (Python + MySQL)

A simple command-line banking system built using **Python and MySQL**.
The project demonstrates backend development fundamentals such as layered architecture, database transactions, and business logic separation.

This application allows users to create customers, open bank accounts, perform deposits and withdrawals, check balances, and view transaction history through a CLI interface.

---

# Features

* Create new customers
* Open Savings or Current accounts
* Deposit money
* Withdraw money
* Check account balance
* View transaction history
* Basic validation for email, phone number, and account rules
* Transaction logging in database

---

# Tech Stack

Language

* Python 3

Database

* MySQL

Library

* mysql-connector-python

Architecture

* Layered Architecture (CLI → Services → DAO → Database)

---

# Project Structure

```
banking-system-cli/
│
├── config.py        # Database configuration
├── db.py            # Database connection handler
├── dao.py           # SQL queries (Data Access Layer)
├── services.py      # Business logic
├── main.py          # CLI application
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Architecture

The project follows a layered backend architecture.

CLI Layer
Handles user interaction and input through the terminal.

Service Layer
Contains business logic such as:

* deposit validation
* withdrawal rules
* account number generation
* transaction processing

DAO Layer
Handles SQL queries and communicates directly with the database.

Database Layer
MySQL database storing customers, accounts, and transactions.

Flow:

```
CLI (main.py)
      ↓
Services (services.py)
      ↓
DAO (dao.py)
      ↓
MySQL Database
```

---

# Requirements

* Python 3.8+
* MySQL Server
* pip

---

# Installation

## 1 Clone the repository

```
git clone https://github.com/yourusername/banking-system-cli.git
cd banking-system-cli
```

---

## 2 Install dependencies

```
pip install -r requirements.txt
```

---

## 3 Create Database

Open MySQL and run:

```
CREATE DATABASE banking_system;
```

---

## 4 Create Tables

```
CREATE TABLE customers(
customer_id BIGINT AUTO_INCREMENT PRIMARY KEY,
first_name VARCHAR(50),
last_name VARCHAR(50),
email VARCHAR(100) UNIQUE,
phone VARCHAR(10),
date_of_birth DATE
);

CREATE TABLE accounts(
account_id BIGINT AUTO_INCREMENT PRIMARY KEY,
account_number VARCHAR(20) UNIQUE,
customer_id BIGINT,
account_type ENUM('SAVINGS','CURRENT'),
balance DECIMAL(15,2),
currency VARCHAR(5) DEFAULT 'INR',
status ENUM('ACTIVE','CLOSED') DEFAULT 'ACTIVE',
opened_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
closed_at TIMESTAMP NULL,
FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

CREATE TABLE transactions(
txn_id BIGINT AUTO_INCREMENT PRIMARY KEY,
from_account_id BIGINT,
to_account_id BIGINT,
amount DECIMAL(15,2),
txn_type ENUM('DEPOSIT','WITHDRAW','TRANSFER'),
txn_status ENUM('SUCCESS','FAILED'),
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---

# Configure Database Connection

Edit **config.py**

```
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "your_password",
    "database": "banking_system",
    "autocommit": False
}
```

---

# Running the Application

Run the CLI program:

```
python main.py
```

Menu:

```
1. Create customer
2. Create Account
3. Deposit
4. Withdraw
5. Check Balance
6. Transaction History
7. Exit
```

---

# Example Usage

Example workflow:

1 Create Customer
2 Open Account
3 Deposit Money
4 Withdraw Money
5 Check Balance
6 View Transaction History

---

# Concepts Demonstrated

* Python CLI applications
* MySQL database integration
* Layered backend architecture
* Data Access Object (DAO) pattern
* Transaction management (commit / rollback)
* Input validation
* Business logic separation

---

# Future Improvements

* REST API using FastAPI
* Transfer between accounts
* Authentication
* Logging system
* Unit testing
* Docker support
* Web interface

---

# License

This project is for learning and educational purposes.
