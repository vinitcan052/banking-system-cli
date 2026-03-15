import mysql.connector 
from db import get_connection
from dao import *

def add_customer(conn,first_name, last_name, email, phone, date_of_birth):
    email = email.strip().lower()
    
    if email.count("@")!=1 or " " in email:
        return "Invalid Email"

    local,domain = email.split("@")
    valid = (len(local)>0 and len(domain)>0 and domain.count(".")>=1 and domain[-1] != "." and domain[0] != "." and len(phone) == 10 and phone.isdigit())
    try:
        if valid:
            cursor = conn.cursor()
            create = create_customer(cursor, first_name, last_name, email, phone, date_of_birth)
            return "Customer Added Successfully", create
        else :
            return "Invalid Input"

    except mysql.connector.Error as err:
        if err.errno == 1062:
            return "Customer already exists"
        else:
            return str(err)

def open_account(conn, customer_id, account_type, initial_deposit=0.0):
    cursor = conn.cursor()

    customer = get_customer_by_id(cursor, customer_id)

    if customer is None:
        raise ValueError("Customer does not exist")

    account_type = account_type.upper()

    if account_type not in {"SAVINGS", "CURRENT"}:
        raise ValueError("Invalid account type")
    
    if initial_deposit >= 500 and account_type == "SAVINGS":
        balance = initial_deposit
    elif initial_deposit >= 1000 and account_type == "CURRENT":
        balance = initial_deposit
    else :
        raise ValueError("Invalid Opening amount (minimum 500 for SAVINGS) and (Minimum 1000 for CURRENT)")
    
    account_number = 0
    if account_type == "CURRENT":
        prefix = "CA"
    elif account_type == "SAVINGS":
        prefix = "SB"

    last_num = get_last_account_number_by_prefix(cursor,prefix)

    if last_num is None:
        seq = 1
    else :
        seq = int(last_num[2:])+1
        
    formatted = f"{seq:06d}"
    account_number = prefix + formatted

    result = create_account(cursor, customer_id, account_number, account_type, balance)
    
    return result,account_number

def deposit(conn,account_number,amount):
    if amount <= 0:
        raise ValueError("Deposit amount must be positive")

    cursor = conn.cursor()
    account = get_account_by_number(cursor,account_number)
    
    if account is None:
        raise ValueError("Account does not Exist")
    
    if account["status"] != "ACTIVE" :
        raise ValueError("Account not Active")

    account_id = account['account_id']
    from_account_id = None

    updated = update_account_balance(cursor, account_id, amount)
    if updated == 0:
        raise ValueError("Deposit failed")
    updated_acc = get_account_by_number(cursor,account_number)
    txn = insert_transaction(cursor,from_account_id,account_id,amount,"DEPOSIT")

    return "Deposit successful",f"New Balance : {updated_acc['balance']}"

def withdraw(conn,account_number,amount):
    if amount <= 0:
        raise ValueError("Withdraw amount must be positive")

    cursor = conn.cursor()
    account = get_account_by_number(cursor,account_number)
    
    if account is None:
        raise ValueError("Account does not Exist")
    
    if account["status"] != "ACTIVE" :
        raise ValueError("Account not Active")

    if account["balance"] < amount:
        raise ValueError("Insufficient Balance")

    account_id = account['account_id']
    to_account_id = None        
    updated = update_account_balance(cursor, account_id, -amount)
    if updated == 0:
        raise ValueError("Withdraw Failed")

    txn = insert_transaction(cursor,account_id,to_account_id,amount,"WITHDRAW")
    updated_acc = get_account_by_number(cursor,account_number)

    return "Withdraw successful",f"New Balance : {updated_acc['balance']}"

def check_balance(conn,account_number):
    cursor = conn.cursor()
    account = get_account_by_number(cursor, account_number)

    if account is None:
        raise ValueError("Account does not exist")

    return f"Balance : {account['balance']}"

def txn_history(conn, account_number):

    cursor = conn.cursor()

    account = get_account_by_number(cursor,account_number)
    if account is None:
        raise ValueError("Account does not exist")

    account_id = account["account_id"]

    txns = get_transactions_by_account(cursor, account_id)

    history = []
    for txn in txns:
        if txn["to_account_id"] == account_id:
            direction = "CR"
        else:
            direction = "DR"

        history.append({
            "date": txn["created_at"],
            "type": txn["txn_type"],
            "direction": direction,
            "amount": txn["amount"]
        })

    return history
