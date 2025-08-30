import mysql.connector as sql

def connect_db():
    try:
        conn = sql.connect(
            host='localhost',
            user='root',
            password='Root@123',
            database='banking_system'
        )
        print("Connection Done")
        return conn
    except sql.Error as e:
        print("Error while connecting to database:", e)
        return None


"""CREATE DATABASE IF NOT EXISTS banking_system;

USE banking_system;

CREATE TABLE users (
    account_number VARCHAR(20) PRIMARY KEY,
    user_name VARCHAR(100),
    pin VARCHAR(10),
    balance DECIMAL(10,2) DEFAULT 1000.00,
    email VARCHAR(100)
);


CREATE TABLE transactions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    account_number VARCHAR(20),
    transaction_type VARCHAR(100),
    amount DECIMAL(10,2),
    transaction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE transactions MODIFY COLUMN transaction_type VARCHAR(50);

"""
