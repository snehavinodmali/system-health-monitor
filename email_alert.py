import os
import smtplib
from email.message import EmailMessage


def send_email(subject, body):

    sender_email = os.getenv("SENDER_EMAIL")
    receiver_email = os.getenv("RECEIVER_EMAIL")
    app_password = os.getenv("EMAIL_APP_PASSWORD")

    if not sender_email or not receiver_email or not app_password:
        print("Email settings are missing!")
        return

    message = EmailMessage()
    message["Subject"] = subject
    message["From"] = sender_email
    message["To"] = receiver_email
    message.set_content(body)

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender_email, app_password)
            server.send_message(message)

        print("Email alert sent successfully!")

    except Exception as e:
        print("Email sending failed:", e)