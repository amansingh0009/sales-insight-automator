import os
import smtplib
from email.mime.text import MIMEText

SENDGRID_API_KEY = os.getenv("SENDGRID_API_KEY")
SMTP_USER = os.getenv("SMTP_USER")
SMTP_PASS = os.getenv("SMTP_PASS")


def send_email(recipient: str, body: str):
    """Send summary via SMTP or SendGrid depending on configuration."""
    if SENDGRID_API_KEY:
        import requests
        url = "https://api.sendgrid.com/v3/mail/send"
        payload = {
            "personalizations": [{"to": [{"email": recipient}]}],
            "from": {"email": os.getenv("EMAIL_FROM", SMTP_USER)},
            "subject": "Sales Summary",
            "content": [{"type": "text/plain", "value": body}],
        }
        headers = {
            "Authorization": f"Bearer {SENDGRID_API_KEY}",
            "Content-Type": "application/json",
        }
        r = requests.post(url, json=payload, headers=headers)
        r.raise_for_status()
    else:
        msg = MIMEText(body)
        msg["Subject"] = "Sales Summary"
        msg["From"] = SMTP_USER
        msg["To"] = recipient
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(SMTP_USER, SMTP_PASS)
            server.send_message(msg)
