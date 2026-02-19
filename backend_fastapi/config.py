import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    PORT = int(os.getenv("PORT", 8000))
    # Microsoft Graph API Configuration
    AZURE_CLIENT_ID = os.getenv("AZURE_CLIENT_ID")
    AZURE_TENANT_ID = os.getenv("AZURE_TENANT_ID")
    AZURE_CLIENT_SECRET = os.getenv("AZURE_CLIENT_SECRET")
    # The email address to send FROM and TO (must be an account in the tenant)
    EMAIL_SENDER = os.getenv("EMAIL_SENDER")

settings = Settings()
