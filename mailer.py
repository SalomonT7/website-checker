import os
import smtplib
from email.message import EmailMessage


def send_email(alert):
    # Use a local SMTP inbox for practice.
    message = EmailMessage()
    message["From"] = os.getenv("ALERT_FROM", "checker@example.test")
    message["To"] = os.getenv("ALERT_TO", "inbox@example.test")
    message["Subject"] = alert["subject"]
    message.set_content(alert["body"])

    with smtplib.SMTP("127.0.0.1", int(os.getenv("SMTP_PORT", "1025")), timeout=10) as mail:
        mail.send_message(message)
