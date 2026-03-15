from services import *
from db import get_connection

conn = get_connection()



while True:
    user = input("""
1. Create customer
2. Create Account
3. Deposit
4. Withdraw
5. Check Balance
6. Transaction History
7. Exit \n\n---->>>""")
    
    try:
        if user == "1":
            first_name = input("Enter your First Name : ")
            last_name = input("Enter your Last Name : ")
            email = input("Enter your Email : ")
            phone = input("Enter your Mobile no. : ")
            dob = input("Enter your Date of Birth(yyyy-mm-dd) : ")
            result = add_customer(conn,first_name,last_name,email,phone,dob)
            conn.commit()
            print(result)
            
        elif user == "2":
            customer_id = int(input("Enter your Customer ID : "))
            account_type = input("Enter your SAVINGS / CURRENT : ").capitalize()
            initial_deposit = float(input("Enter your Initial Deposit (Minimum 500 for SAVINGS) and (Minimum 1000 for CURRENT : )"))
            result,number = open_account(conn, customer_id, account_type, initial_deposit)
            print(f"Your Account_ID is : {result}",f"\nYour Account_number is : {number}")
            conn.commit()

        elif user == "3":
            account_number = input("Enter your Account Number : ")
            amount = float(input("Enter the Deposit Amount : "))
            result = deposit(conn,account_number,amount)
            print(result)
            conn.commit()

        elif user == "4":
            account_number = input("Enter your Account Number : ")
            amount = float(input("Enter the Withdraw Amount : "))
            result = withdraw(conn,account_number,amount)
            print(result)
            conn.commit()

        elif user == "5":
            account_number = input("Enter your Account Number : ")
            result = check_balance(conn,account_number)
            print(result)

        elif user == "6":
            account_number = input("Enter your Account Number : ")
            rows = txn_history(conn, account_number)

            if not rows:
                print("No transactions found")
            else:
                print("\nDate           Type      Dir      Amount")
                print("---------------------------------------------")
                for r in rows:
                    print(f"{r['date']}  {r['type']:<8}  {r['direction']}   {r['amount']}")

        elif user == "7":
            print("Thanks for visiting")
            break 

    except Exception as e:
        conn.rollback()
        print(e)
        
    finally :
        conn.close()

else:
    print("Invalid Input")
    
    
    
