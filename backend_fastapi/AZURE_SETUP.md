# Microsoft Graph API Setup Guide

To send emails using Microsoft Graph API, you need to register an application in the Azure Portal.

## 1. Register the App
1.  Go to the [Azure Portal](https://portal.azure.com/).
2.  Search for **Microsoft Entra ID** (formerly Azure Active Directory).
3.  Click **App registrations** > **New registration**.
4.  **Name**: Enter a name (e.g., `DoMoreTech-Email-Service`).
5.  **Supported account types**: Select **"Accounts in this organizational directory only"** (Single tenant).
6.  Click **Register**.

## 2. Get Credentials
After registration, you will see the **Overview** page. Copy the following values to your `.env` file:
-   **Application (client) ID** -> `AZURE_CLIENT_ID`
-   **Directory (tenant) ID** -> `AZURE_TENANT_ID`

## 3. Create a Client Secret
1.  In the left sidebar, click **Certificates & secrets**.
2.  Click **New client secret**.
3.  Add a description and set expiration.
4.  **Copy the Value immediately** (you won't see it again) -> `AZURE_CLIENT_SECRET`.

## 4. Add API Permissions
1.  In the left sidebar, click **API permissions**.
2.  Click **Add a permission** > **Microsoft Graph** > **Application permissions** (NOT Delegated).
3.  Search for and select: `Mail.Send`.
4.  Click **Add permissions**.
5.  **Important**: Click **Grant admin consent for [Your Org]** button above the permission list. (Required for Application permissions).

## 5. Update .env File
Update your `backend_fastapi/.env` file:

```env
EMAIL_USER=info@domorewithus.com  # The account sending the emails
AZURE_TENANT_ID=your-tenant-id
AZURE_CLIENT_ID=your-client-id
AZURE_CLIENT_SECRET=your-client-secret
```
