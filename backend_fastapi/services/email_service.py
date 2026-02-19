import msal
import httpx
from config import settings

# Graph API Endpoint
GRAPH_API_ENDPOINT = 'https://graph.microsoft.com/v1.0'

async def get_access_token():
    """Authenticates with Azure AD and returns an access token."""
    app = msal.ConfidentialClientApplication(
        settings.AZURE_CLIENT_ID,
        authority=f"https://login.microsoftonline.com/{settings.AZURE_TENANT_ID}",
        client_credential=settings.AZURE_CLIENT_SECRET,
    )
    
    # The pattern to acquire a token for Graph API
    result = app.acquire_token_silent(["https://graph.microsoft.com/.default"], account=None)

    if not result:
        result = app.acquire_token_for_client(scopes=["https://graph.microsoft.com/.default"])

    if "access_token" in result:
        return result["access_token"]
    else:
        raise Exception(f"Could not acquire token: {result.get('error_description')}")

async def send_contact_email(name: str, email: str, company: str, message: str):
    """Sends an email using Microsoft Graph API."""
    token = await get_access_token()
    
    headers = {
        'Authorization': f'Bearer {token}',
        'Content-Type': 'application/json'
    }

    email_body = {
        "message": {
            "subject": f"New Contact Form Submission from {name}",
            "body": {
                "contentType": "HTML",
                "content": f"""
                <h3>New Contact Request</h3>
                <p><strong>Name:</strong> {name}</p>
                <p><strong>Email:</strong> {email}</p>
                <p><strong>Company:</strong> {company or 'N/A'}</p>
                <p><strong>Message:</strong></p>
                <p>{message}</p>
                """
            },
            "toRecipients": [
                {
                    "emailAddress": {
                        "address": "info@domorewithus.com"
                    }
                }
            ],
            "replyTo": [
                {
                    "emailAddress": {
                        "address": email,
                        "name": name
                    }
                }
            ]
        },
        "saveToSentItems": "false"
    }

    async with httpx.AsyncClient() as client:
        # Send mail from the configured sender
        url = f"{GRAPH_API_ENDPOINT}/users/{settings.EMAIL_SENDER}/sendMail"
        response = await client.post(url, headers=headers, json=email_body)

        if response.status_code != 202:
             raise Exception(f"Failed to send email: {response.text}")
