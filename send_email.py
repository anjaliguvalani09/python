import getpass
import smtplib
import ssl
from email.message import EmailMessage

sender_email = "anjalianjali97652@gmail.com"
receiver_email = "tanishasharma20@gmail.com"
password = getpass.getpass("Enter your email app password: ").replace(" ", "")

# Create Email
msg = EmailMessage()

msg["Subject"] = "Python SMTP Testing"
msg["From"] = sender_email
msg["To"] = receiver_email

msg.set_content("""
Hello Winners Creek Team,

This is a test email sent using Python SMTP Server.

Regards,
Anjali
""")

# SMTP Configuration
smtp_server = "smtp.gmail.com"
smtp_port = 465

context = ssl.create_default_context()

# Send Email
try:
    context = ssl.create_default_context()
    with smtplib.SMTP_SSL(
        smtp_server,
        smtp_port,
        context=context
    ) as server:

        server.login(sender_email, password)

        server.send_message(msg)

    print("Email sent successfully!")

except Exception as e:
    print("Error:", e)