import gradio as gr
### send attachment####
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication

from os  import system as sys
import logging

logging.basicConfig(
    filename='leave_application_loggingfile.log', # name log file ext must be .log
    level=logging.INFO, # set the level of logging
    format='%(asctime)s - %(levelname)s - %(message)s') # date and time



#sender_email_id = ""  #sender emailid
#sender_pwd = "" # https://support.google.com/mail/answer/185833?hl=en

#user_email_id = "" 

def application(emp_name,subject,today_date, emp_contact,emp_email_id,emp_pass_key, emp_id, emp_job_title, company_name,
                recipient_name, recipient_email_id, leave_date,reason):
    
    sender_email_id = emp_email_id  #sender's emailid
    sender_pwd = emp_pass_key   #sender's email passkey
    reciver_email_id = recipient_email_id #reciver's emailid

    email_text = f"""Subject: {subject} on {leave_date}.

From: {emp_name}
Email: {sender_email_id}

To: {recipient_name}
Email: {recipient_email_id}

Dear {recipient_name},

I hope this email finds you well. I am writing to formally request leave as per the details below:

Type of Leave: {subject}
Date(s) or duration of Leave: {leave_date}
Reason for Leave: {reason}


I will ensure that all my pending tasks are either completed before I leave or managed accordingly to avoid any inconvenience. Please let me know if any further adjustments are required from my end.

Key Details:
- Employee ID: {emp_id}
- Job Title: {emp_job_title}
- Contact Number: {emp_contact}

I kindly request you to consider my application and grant me leave for the mentioned duration.

Thank you for your understanding and support.

Best regards,  
Employee Name: {emp_name}  
Job Title: {emp_job_title}
Date: {today_date} 
Company Name: {company_name}  
Contact: {emp_contact}  
"""
    def send_email_attachment(reciver_email_id, email_text):
        print(email_text)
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
            logging.info(f"{sender_email_id} - loginSuccessfully")

            s.send_message(msg)
            logging.info(f"{sender_email_id} - EmailSendSuccessfully")

            return email_text, 'MessageSent'

        except Exception as e:
            logging.error(f"{sender_email_id} - Loginfailed: {e}")
        

    a = send_email_attachment(reciver_email_id,email_text)
    return f'{a[0]}, \n, {a[1]}'

demo = gr.Interface(
    fn=application,
    inputs=[
           
        gr.Textbox(label="Enter your name:"),
        gr.Dropdown(choices=["Half-Day Leave", "One-Day Leave", "Sick Leave (SL) / Medical Leave", "Casual Leave (CL)", "Privilege Leave (PL)","Maternity Leave (ML)","Paternity Leave (PL)","Compensatory Off (Comp-Off)","Marriage Leave","Leave Without Pay (LWP)","Bereavement Leave"], label="Select leave subject:"),
        gr.Textbox(label="Enter today's date:"),
        gr.Number(label="Enter your Contact Number:"),
        gr.Textbox(label="Enter your Email ID:"),
        gr.Textbox(label="Enter your 16 Digit Email Pass Key(Link for genrate your email Pass Key and Copy it:(https://support.google.com/mail/answer/185833?hl=enhttps://support.google.com/mail/answer/185833?hl=en):"),
        gr.Textbox(label="Enter your Employee ID:"),
        gr.Textbox(label="Enter your Department or Job Title:"),
        gr.Textbox(label="Enter your Company name:"),
        gr.Textbox(label="Enter Recipient's Name or Designation:"),
        gr.Textbox(label="Enter Recipient's Email ID (Email will be sent directly on this Email id,Please enter carefully ):"),
        gr.Textbox(label="Enter leave date and duration (e.g.,(01/01/2025 to 05/01/2025),if you select Half-day Leave So enter Half day Leave date and time e.g.,(01/01/2025 from 3:00 PM to 7:00 PM)):"),
        gr.Textbox(label="Enter Reason (e.g., medical appointment, personal work, etc.):"),
        
    ],
    outputs=gr.Textbox(label="Generated Leave Application"),
    title="Leave Application Generator",
    description="Generate a professional leave application by providing the required details."
)

demo.launch()
