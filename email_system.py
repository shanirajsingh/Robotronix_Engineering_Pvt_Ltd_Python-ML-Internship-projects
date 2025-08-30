import random

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


def otp_genrater(user_id,subject):
        #print(email_text)
        sender_email_id = ""
        sender_pwd = ""
        reciver_email_id = user_id
        subject = subject
        otp = random.randint(100000, 999999) #genrate 6 digit otp 
        email_text = f"{otp} is the OTP to login into the Banking System."
        try:    
            msg = MIMEMultipart()
            msg['From'] = sender_email_id
            msg['To'] = reciver_email_id
            msg['Subject'] = subject
            body = email_text
            msg.attach(MIMEText(body,'plain'))
            s = smtplib.SMTP('smtp.gmail.com', 587)
            s.starttls()
            s.login(sender_email_id, sender_pwd.strip())  
            #logging.info(f"{sender_email_id} - loginSuccessfully")

            s.send_message(msg)
            #logging.info(f"{sender_email_id} - EmailSendSuccessfully")

            print(f"'MessageSent'{otp}")
            return(otp)

        except Exception as e:
            print(e)
            #logging.error(f"{sender_email_id} - Loginfailed: {e}")

def send_email_attachment(email_id, account_number, user_name, pin):
        sender_email_id = "shanirajsinghchouhan@gmail.com"
        sender_pwd = "dzvtoaetrgtvslbu"
        reciver_email_id = email_id
        subject = "Your Account Credentials"
        email_text = f"""
Dear {user_name},
Welcome to Banking Management System!
Your account has been successfully created. Please find your login credentials below:
User Name: {user_name}
Account Number: {account_number}
Password: {pin}

Best regards,
Shaniraj Singh Chouhan
MCA Final Year Student
shanirajsinghchouhan@gmail.com"""
        try:    
            msg = MIMEMultipart()
            msg['From'] = sender_email_id
            msg['To'] = reciver_email_id
            msg['Subject'] = subject
            body = email_text
            msg.attach(MIMEText(body,'plain'))
            s = smtplib.SMTP('smtp.gmail.com', 587)
            s.starttls()
            s.login(sender_email_id, sender_pwd.strip())  
            #logging.info(f"{sender_email_id} - loginSuccessfully")

            s.send_message(msg)
            #logging.info(f"{sender_email_id} - EmailSendSuccessfully")

            print(f"emailSent {account_number}")

        except Exception as e:
            print(e)
            #logging.error(f"{sender_email_id} - Loginfailed: {e}")
