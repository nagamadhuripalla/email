import smtplib
import os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv(dotenv_path=Path(".env"))

EMAIL_HOST = os.getenv("EMAIL_HOST")
EMAIL_PORT = os.getenv("EMAIL_PORT")
EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

if EMAIL_PORT is None:
    raise ValueError("EMAIL_PORT is missing in .env")

EMAIL_PORT = int(EMAIL_PORT)

recipients = [
    "nagamadhuripalla@gmail.com",
    "pujithapalla321@gmail.com",
    "narasimhapalla8804@gmail.com"
    
]

message = """Subject: Data Analytics Notification

Hello friends,
This is your friend Naga Madhuri Palla.

You are my friend in my words, but I don't know from your side.
Please do not reply to this email.

Regards,
Naga Madhuri Palla
"""

server = smtplib.SMTP(EMAIL_HOST, EMAIL_PORT)
server.starttls()
server.login(EMAIL_USER, EMAIL_PASSWORD)

for receiver in recipients:
    server.sendmail(EMAIL_USER, receiver, message)
    print(f"Email sent successfully to {receiver}")

server.quit()