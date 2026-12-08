import os
import smtplib
import ssl
from email.message import EmailMessage
import argparse


def send_email(sender, recipient, subject, body):
    smtp_host = os.getenv("SMTP_HOST", "smtp.gmail.com")
    smtp_port = int(os.getenv("SMTP_PORT", "587"))
    smtp_user = os.getenv("SMTP_USER")
    smtp_password = os.getenv("SMTP_PASSWORD")

    if not smtp_user or not smtp_password:
        raise ValueError("Set SMTP_USER and SMTP_PASSWORD environment variables")
    if smtp_port not in (465, 587):
        raise ValueError("SMTP_PORT must be 465 or 587")

    message = EmailMessage()
    message["From"] = sender
    message["To"] = recipient
    message["Subject"] = subject
    message.set_content(body)

    if smtp_port == 465:
        context = ssl.create_default_context()
        with smtplib.SMTP_SSL(smtp_host, smtp_port, context=context, timeout=30) as server:
            server.login(smtp_user, smtp_password)
            server.send_message(message)
    else:
        with smtplib.SMTP(smtp_host, smtp_port, timeout=30) as server:
            server.starttls(context=ssl.create_default_context())
            server.login(smtp_user, smtp_password)
            server.send_message(message)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Send an email using SMTP")
    parser.add_argument("recipient", nargs="?", default="tanishaasharma20@gmail.com")
    parser.add_argument("subject", nargs="?", default="application")
    parser.add_argument("body", nargs="?", default="This is a test email sent using Python SMTP.")
    parser.add_argument("--sender", default=os.getenv("SMTP_USER", "anjalianjali97652@gmail.com"))
    args = parser.parse_args()

    if not args.sender:
        parser.error("Set SMTP_USER or pass --sender")

    send_email(args.sender, args.recipient, args.subject, args.body)
    print("Email sent successfully")