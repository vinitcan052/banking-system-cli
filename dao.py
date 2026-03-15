
def create_customer(cursor,first_name,last_name,email,phone,date_of_birth):
    insert = """
        INSERT INTO customers (
            first_name,
            last_name,
            email,
            phone,
            date_of_birth
        )
        VALUES (%s, %s, %s, %s, %s)
    """
    cursor.execute(insert,(first_name,last_name,email,phone,date_of_birth))
    return cursor.lastrowid
    
def create_account(cursor, customer_id, account_number, account_type, balance):
    insert = """
        INSERT INTO accounts (
            account_number,
            customer_id,
            account_type,
            balance
        )
        VALUES (%s, %s, %s, %s)
    """
    cursor.execute(insert, (account_number, customer_id, account_type, balance))
    
    return cursor.lastrowid

def get_account_by_id(cursor, account_id):
    query = """
        SELECT
            account_id,
            account_number,
            customer_id,
            account_type,
            balance,
            currency,
            status,
            opened_at,
            closed_at
        FROM accounts
        WHERE account_id = %s
    """
    cursor.execute(query, (account_id,))
    row = cursor.fetchone()

    if row is None:
        return None

    return {
        "account_id": row[0],
        "account_number": row[1],
        "customer_id": row[2],
        "account_type": row[3],
        "balance": row[4],
        "currency": row[5],
        "status": row[6],
        "opened_at": row[7],
        "closed_at": row[8],
    }

def get_account_by_number(cursor, account_number):
    query = """
        SELECT
            account_id,
            account_number,
            customer_id,
            account_type,
            balance,
            currency,
            status,
            opened_at,
            closed_at
        FROM accounts
        WHERE account_number = %s
    """
    cursor.execute(query, (account_number,))
    row = cursor.fetchone()

    if row is None:
        return None

    return {
        "account_id": row[0],
        "account_number": row[1],
        "customer_id": row[2],
        "account_type": row[3],
        "balance": row[4],
        "currency": row[5],
        "status": row[6],
        "opened_at": row[7],
        "closed_at": row[8],
    }

def get_account_by_customer_id(cursor, customer_id):
    query = """
        SELECT
            account_id,
            account_number,
            customer_id,
            account_type,
            balance,
            currency,
            status,
            opened_at,
            closed_at
        FROM accounts
        WHERE customer_id = %s
    """
    cursor.execute(query, (customer_id,))
    rows = cursor.fetchall()

    accounts = []
    for row in rows:
        accounts.append({
        "account_id": row[0],
        "account_number": row[1],
        "customer_id": row[2],
        "account_type": row[3],
        "balance": row[4],
        "currency": row[5],
        "status": row[6],
        "opened_at": row[7],
        "closed_at": row[8],
    })

    return accounts

def get_last_account_number_by_prefix(cursor,prefix):
    query = """
        select max(account_number) from accounts
        where account_number like %s
        """
    cursor.execute(query,(prefix+"%",))
    row = cursor.fetchone()
    if row[0] is None:
        return None
    else :
        return row[0]

def update_account_balance(cursor,account_id,amount):
    query = """
        update accounts
        set balance = balance+%s
        where account_id = %s"""
    cursor.execute(query,(amount,account_id))
    return cursor.rowcount

def insert_transaction(cursor,from_account_id,to_account_id,amount,txn_type):
    query = """
        insert into transactions(
        from_account_id,
        to_account_id,
        amount,
        txn_type,
        txn_status)
        values(%s,%s,%s,%s,'SUCCESS')"""
    cursor.execute(query,(from_account_id,to_account_id,amount,txn_type))
    return cursor.lastrowid

def get_transactions_by_account(cursor,account_id):
    query = """
        SELECT
            txn_id,
            from_account_id,
            to_account_id,
            amount,
            txn_type,
            txn_status,
            created_at
        FROM transactions
        WHERE from_account_id = %s OR to_account_id = %s order by created_at desc
    """
    cursor.execute(query, (account_id,account_id))
    rows = cursor.fetchall()

    transaction = []
    for row in rows:
        transaction.append({
        "txn_id": row[0],
        "from_account_id": row[1],
        "to_account_id": row[2],
        "amount": row[3],
        "txn_type": row[4],
        "txn_status": row[5],
        "created_at": row[6],
    })

    return transaction

def get_customer_by_id(cursor, customer_id):
    query = """
        SELECT customer_id
        FROM customers
        WHERE customer_id = %s
    """
    cursor.execute(query, (customer_id,))
    row = cursor.fetchone()

    if row is None:
        return None
    else:
        return {"customer_id": row[0]}

    


