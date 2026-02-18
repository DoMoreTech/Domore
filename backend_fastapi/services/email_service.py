import aiosmtplib
from email.message import EmailMessage
from config import settings

async def send_contact_email(name: str, email: str, company: str, message: str):
    msg = EmailMessage()
    msg["From"] = settings.EMAIL_USER
    msg["To"] = "info@domorewithus.com"
    msg["Subject"] = f"New Contact Form Submission from {name}"
    msg["Reply-To"] = email

    html_content = f"""
    <h3>New Contact Request</h3>
    <p><strong>Name:</strong> {name}</p>
    <p><strong>Email:</strong> {email}</p>
    <p><strong>Company:</strong> {company or 'N/A'}</p>
    <p><strong>Message:</strong></p>
    <p>{message}</p>
    """
    msg.set_content(html_content, subtype="html")

    await aiosmtplib.send(
        msg,
        hostname="smtp.gmail.com",
        port=587,
        start_tls=True,
        username=settings.EMAIL_USER,
        password=settings.EMAIL_PASS,
    )
