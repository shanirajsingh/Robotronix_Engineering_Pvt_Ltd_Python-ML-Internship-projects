import email_system as ems
import random
import os
from decimal import Decimal
from dbms import connect_db


class User:
    def __init__(self,account_number,user_name,pin,email):
        self.account_number = account_number
        self.user_name = user_name
        self.pin = pin
        self.balance = 1000.00  # Initial balance for each user
        self.email_name = email

class Oprations:
    def __init__(self):
        self.existing_accounts = [] # List to store account numbers

    def generate_unique_account_number(self):
        while True:
            self.account_number = str(random.randint(1000000000,9999999999))
            if self.account_number not in self.existing_accounts:
                self.existing_accounts.append(self.account_number)
                return self.account_number
            
    def add_user(self,email_id, account_number, user_name, pin):
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO users (account_number, user_name, pin, email) VALUES (%s, %s, %s, %s)", (account_number, user_name, pin, email_id))
        conn.commit()
        conn.close()
        ems.send_email_attachment(email_id, account_number, user_name, pin)
        print(f"User {account_number} - {user_name} created successfully.")

        folder = "Desktop/vs code projects/bank_statements" #create bank_statement folder if it not exist
        if not os.path.exists(folder):
            os.makedirs(folder)

        f = open(f"Desktop/vs code projects/bank_statements/{account_number}-{user_name}","w") #write account opening balance in account statement file
        f.write(f"Deposite $1000.0, New balance: $1000.0\n")
        f.close()
        user = self.login(account_number, pin)
        return user
       

    def login(self, account_number, pin):
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("SELECT account_number, user_name, pin, balance, email FROM users WHERE account_number=%s AND pin=%s", (account_number, pin))
        result = cursor.fetchone()
        conn.close()
        if result:
            account_number, user_name, pin, balance, email = result # unpack values
            user = User(account_number, user_name, pin, email)
            user.balance = float(balance)
            print(f"User {user.user_name} login successful.")
            return user
        else:
            print("USER NOT FOUND")
            return None


    def account_details(self,user):
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("SELECT account_number, user_name, pin, balance, email FROM users WHERE account_number=%s", (user.account_number,))
        result = cursor.fetchone()
        conn.close()
        if result:
            user_name = result[1]
            user_account_number = result[0]
            user_pin = result[2]
            user_balance = result[3]
            user_email_id = result[4]
            print(f"""
{user_name} your account details is below :
Account Holder : {user_name}
Account Number : {user_account_number}
Email Address  : {user_email_id}
Login Password : {user_pin}
Account Balance: ${user_balance}
""")           
        else:
            print("USER NOT FOUND")
            
    def withdraw(self, user, amount):
        amount = Decimal(str(amount))  # Convert float to Decimal safely
        user.balance = Decimal(str(user.balance)) # Convert float to Decimal safely
        conn = connect_db()
        cursor = conn.cursor()
        if user.balance - amount >= Decimal('100.00'): 
            user.balance -= amount
            cursor.execute("UPDATE users SET balance=%s WHERE account_number=%s", (user.balance, user.account_number))
            cursor.execute("INSERT INTO transactions (account_number, transaction_type, amount) VALUES (%s, %s, %s)",
                    (user.account_number, "withdraw", amount))
            conn.commit()
            conn.close()
            print(f"Withdrew ${amount}. New balance: ${user.balance}")
        
            f = open(f"Desktop/vs code projects/bank_statements/{user.account_number}-{user.user_name}","a")
            f.write(f"Withdraw ${amount}, New balance: ${user.balance}\n")
            f.close()
        else:
            print("Insufficient balance.")

    def deposit(self, user, amount):  
        amount = Decimal(str(amount))  # Convert float to Decimal safely
        user.balance = Decimal(str(user.balance)) # Convert float to Decimal safely
        conn = connect_db()
        cursor = conn.cursor()
        user.balance += amount
        cursor.execute("UPDATE users SET balance=%s WHERE account_number=%s", (user.balance, user.account_number))
        cursor.execute("INSERT INTO transactions (account_number, transaction_type, amount) VALUES (%s, %s, %s)",
                    (user.account_number, "Deposit", amount))
        conn.commit()
        conn.close()

        print(f"Deposited ${amount}. New balance: ${user.balance}")

        f = open(f"Desktop/vs code projects/bank_statements/{user.account_number}-{user.user_name}","a")
        f.write(f"Deposite ${amount}, New balance: ${user.balance}\n")
        f.close()

    def transfer(self, user, recipient_account_no, amount):
        conn = connect_db()
        cursor = conn.cursor()

        if user.account_number == recipient_account_no:
            print("Cannot transfer to your own account.")
            conn.close()
            return
        
        amount = Decimal(str(amount))  # Convert float to Decimal safely
        user.balance = Decimal(str(user.balance)) # Convert float to Decimal safely

        # Fetch recipient details
        cursor.execute("SELECT user_name, balance FROM users WHERE account_number = %s", (recipient_account_no,))
        result = cursor.fetchone()

        if result:
            recipient_name, recipient_balance = result  # unpack recipient data
            recipient_balance = Decimal(str(recipient_balance))
    
            if user.balance - amount >= Decimal('100.00'): 
                user.balance -= amount
                recipient_balance += amount

                # Update both users' balances
                cursor.execute("UPDATE users SET balance=%s WHERE account_number=%s", (user.balance, user.account_number))
                cursor.execute("UPDATE users SET balance=%s WHERE account_number=%s", (recipient_balance, recipient_account_no))

                # Record both transactions
                cursor.execute("INSERT INTO transactions (account_number, transaction_type, amount) VALUES (%s, %s, %s)",
                            (user.account_number, f"transferred to A/C - {recipient_account_no}", amount))
                cursor.execute("INSERT INTO transactions (account_number, transaction_type, amount) VALUES (%s, %s, %s)",
                            (recipient_account_no, f"received from A/C - {user.account_number}", amount))

                conn.commit()
                conn.close()

                print(f"${amount} Transferred to A/C - {recipient_account_no}, New balance: ${user.balance}")
                print(f"${amount} Received from A/C - {user.account_number}, New balance: ${recipient_balance}")

                # Transaction record for sender
                with open(f"Desktop/vs code projects/bank_statements/{user.account_number}-{user.user_name}", "a") as f:
                    f.write(f"${amount} Transferred to A/C - {recipient_account_no}, New balance: ${user.balance}\n")

                # Transaction record for recipient
                with open(f"Desktop/vs code projects/bank_statements/{recipient_account_no}-{recipient_name}", "a") as f:
                    f.write(f"${amount} Received from A/C - {user.account_number}, New balance: ${recipient_balance}\n")

            else:
                print("Insufficient balance for transfer.")
                conn.close()
        else:
            print("Recipient not found.")
            conn.close()

    
    def show_balance(self, user):
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("SELECT balance FROM users WHERE account_number=%s", (user.account_number,))
        result = cursor.fetchone()
        conn.close()
        if result:
            user.balance = result[0]  # Update user's balance in object too
            return f"Current Balance: ${user.balance}"
        else:
            return "User not found."
   
    def show_transaction_history(self,user):
        file_path = f"Desktop/vs code projects/bank_statements/{user.account_number}-{user.user_name}"
        if os.path.exists(file_path):
            with open(file_path, "r") as f:
                lines = f.readlines()
                if lines:
                    for line in lines:
                        print(line, end="")
                else:
                    print("No transactions found.")
        else:
            print("Transaction history file not found.")
        
def main():
    opt = Oprations()
    
    while True:
        print("\nWelcome to Banking System ")
        print("1. Login")
        print("2. Sign In")
        print("3. Quit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            account_number = input("Enter Your Account Number: ").strip()
            pin = input("Enter Password: ").strip()
            user = opt.login(account_number, pin)

        elif choice == "2":
            print("***Enter your Sign In Details***")
            email_id = input("Enter Your Email ID (email) shanirajsinghchouhan@gmail.com: ").strip()
            if email_id.endswith(".com"):
                subject = "One Time Password for login your Bank Account"
                otp = ems.otp_genrater(email_id,subject)  # send otp throgh email_system.py file

                entered_otp = input("Enter OTP sent to your email: ").strip()
                if str(otp) != entered_otp.strip():
                    print(" OTP verification failed.")
                    continue
                user_name = input("Enter User Name: ").strip().title()
                pin = input("Set Password: ").strip()
                account_number = opt.generate_unique_account_number()
                user = opt.add_user(email_id, account_number, user_name, pin)
            else:
                print("Enter Valid Email Address!")
                

        elif choice == "3":
            break
        else:
            print("Invalid choice. Please try again.")
            break
            
        if user:
            

            while True:
                print("\nUser Menu:")
                print("1. Transactions History")
                print("2. Withdraw")
                print("3. Deposit")
                print("4. Transfer")
                print("5. Check_Balance")
                print("6. Account Details")
                print("7. Quit")
                user_choice = input("Enter your choice: ").strip()

                if user_choice == "1":
                    print(opt.show_transaction_history(user))
                elif user_choice == "2":
                    amount = float(input("Enter amount to withdraw: "))
                    if amount > 0:
                        opt.withdraw(user, amount)
                    else:
                        print("Enter Positive Amount")
                        continue
                elif user_choice == "3":
                    amount = float(input("Enter amount to deposit: "))
                    if amount > 0:
                        opt.deposit(user, amount)
                    else:
                        print("Enter Positive Amount")
                        continue
                elif user_choice == "4":
                    recipient_account_no = input("Enter recipient's Account Number: ").strip()
                    amount = float(input("Enter amount to transfer: "))
                    if amount > 0:
                        opt.transfer(user, recipient_account_no, amount)
                    else:
                        print("Enter Positive Amount")
                        continue
                elif user_choice == "5":
                    print(opt.show_balance(user))
                elif user_choice == "6":
                    opt.account_details(user)
                elif user_choice == "7":
                    print("THANK YOU FOR USING OUR BANKING SYSTEM")
                    break
                else:
                    print("Invalid choice. Please try again.")
        else:
            print("Login failed. Please try again.")

if __name__ == "__main__":
    main()


