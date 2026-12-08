import os
import smtplib
import ssl
import argparse
from email.message import EmailMessage


DEFAULT_SENDER = "anjalianjali97652@gmail.com"
DEFAULT_RECIPIENT = "tanishaasharma20@gmail.com"


def send_email(sender, recipient, subject, body):
    smtp_host = os.getenv("SMTP_HOST", "smtp.gmail.com")
    smtp_user = os.getenv("SMTP_USER", sender)
    smtp_password = os.getenv("SMTP_PASSWORD")

    try:
        smtp_port = int(os.getenv("SMTP_PORT", "587"))
    except ValueError as error:
        raise ValueError("SMTP_PORT must be a number") from error

    if not smtp_user or not smtp_password:
        raise ValueError("Set SMTP_USER and SMTP_PASSWORD environment variables")
    if smtp_port not in (465, 587):
        raise ValueError("SMTP_PORT must be 465 or 587")

    message = EmailMessage()
    message["From"] = sender
    message["To"] = recipient
    message["Subject"] = subject
    message.set_content(body)

    try:
        context = ssl.create_default_context()
        if smtp_port == 465:
            with smtplib.SMTP_SSL(
                smtp_host, smtp_port, context=context, timeout=30
            ) as server:
                server.login(smtp_user, smtp_password)
                server.send_message(message)
        else:
            with smtplib.SMTP(
                smtp_host, smtp_port, timeout=30
            ) as server:
                server.ehlo()
                server.starttls(context=context)
                server.ehlo()
                server.login(smtp_user, smtp_password)
                server.send_message(message)
    except (smtplib.SMTPException, OSError, ssl.SSLError) as error:
        raise RuntimeError(f"Email sending failed: {error}") from error


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Send an email using SMTP")
    parser.add_argument("recipient", nargs="?", default=DEFAULT_RECIPIENT)
    parser.add_argument("subject", nargs="?", default="application")
    parser.add_argument("body", nargs="?", default="This is a test email sent using Python SMTP.")
    parser.add_argument("--sender", default=DEFAULT_SENDER)
    args = parser.parse_args()

    if not args.sender:
        parser.error("Set SMTP_USER or pass --sender")

    send_email(args.sender, args.recipient, args.subject, args.body)
    print("Email sent successfully")