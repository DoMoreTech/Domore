# DoMoreTech Web Application Documentation

## 1. Project Overview
**DoMoreTech** is a corporate website for a technology consulting and solutions company. It features a modern, responsive design and a functional contact form.

### Architecture
The project is split into two distinct parts:
-   **Frontend**: A static website built with HTML, CSS, and Vanilla JavaScript.
-   **Backend**: A Python FastAPI server that handles the contact form submissions and email sending.

---

## 2. Technology Stack

### Frontend
-   **HTML5**: Semantic markup.
-   **CSS3**: Custom styling with CSS variables (no frameworks like Bootstrap/Tailwind). Features glassmorphism and responsive grid layouts.
-   **JavaScript (ES6+)**: Handles scroll effects, navbar toggling, and form submission logic.

### Backend
-   **Python 3.9+**: Core programming language.
-   **FastAPI**: Modern, fast web framework for building APIs.
-   **Uvicorn**: ASGI web server implementation.
-   **Pydantic**: Data validation for API request bodies.
-   **msal**: Microsoft Authentication Library for authenticating with Azure AD.
-   **httpx**: Asynchronous HTTP client used to interact with the Microsoft Graph API.

---

## 3. Project Structure

```
domore/
├── backend_fastapi/        # Backend Code
│   ├── routes/             # API Route handlers
│   ├── services/           # Business logic (Email service)
│   ├── config.py           # Configuration management
│   ├── main.py             # App entry point
│   ├── models.py           # Pydantic data models
│   ├── requirements.txt    # Python dependencies
│   └── .env                # Environment variables (Gitignored)
│
├── frontend_static/        # Frontend Code
│   ├── assets/             # Images and Icons
│   ├── css/                # Stylesheets
│   ├── js/                 # JavaScript files
│   ├── index.html          # Main landing page
│   └── coming-soon.html    # Placeholder page
│
└── .gitignore              # Git ignore file
```

---

## 4. Setup & Installation

### Prerequisites
-   **Python 3.9** or higher installed.
-   **Git** installed.

### Back-end Setup
1.  Navigate to the project root.
2.  Create a virtual environment (optional but recommended):
    ```bash
    python -m venv .venv
    ```
3.  Activate the virtual environment:
    -   **Windows**: `.venv\Scripts\activate`
    -   **Mac/Linux**: `source .venv/bin/activate`
4.  Navigate to the backend folder:
    ```bash
    cd backend_fastapi
    ```
5.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
6.  **Configuration**:
    -   Create a `.env` file in `backend_fastapi/` (if not present).
    -   Add the following variables:
        ```env
        PORT=8000
        AZURE_TENANT_ID=your-tenant-id
        AZURE_CLIENT_ID=your-client-id
        AZURE_CLIENT_SECRET=your-client-secret
        EMAIL_SENDER=info@domorewithus.com
        ```

### Front-end Setup
No installation is required for the frontend as it is static. You just need a way to serve the files (e.g., Live Server extension in VS Code, or Python `http.server`).

---

## 5. Running the Application

### 1. Start the Backend Server
From the `backend_fastapi` directory:
```bash
# Using Python module syntax (Recommended)
python -m uvicorn main:app --reload

# OR direct command if on PATH
uvicorn main:app --reload
```
The server will start at `http://localhost:8000`.

### 2. Start the Frontend
From the `frontend_static` directory, you can run a simple Python server:
```bash
cd frontend_static
python -m http.server 5173
```
Open your browser and visit `http://localhost:5173`.

---

## 6. API Endpoints

### `POST /api/contact`
Receives contact form submissions and sends an email.

**Request Body (JSON):**
```json
{
  "name": "User Name",
  "email": "user@example.com",
  "company": "User Company (Optional)",
  "message": "Hello, I would like to..."
}
```

**Response:**
-   `200 OK`: `{"success": true, "message": "Message received successfully!"}`
-   `500 Internal Server Error`: If email sending fails.

---

## 7. Configuration Details

### Email Configuration
To change where the contact form emails are sent or the reply-to address, modify the `email_body` JSON structure in `backend_fastapi/services/email_service.py`. The sender must be defined by the `EMAIL_SENDER` environment variable and must belong to your Azure tenant.

> [!NOTE]
> See `backend_fastapi/AZURE_SETUP.md` for complete instructions on creating the Azure App Registration and configuring API permissions (Mail.Send).

### CORS Configuration
Cross-Origin Resource Sharing is configured in `backend_fastapi/main.py`. Update the `origins` list if you deploy the frontend to a different domain.

---

## 8. Deployment Guide (Brief)

### Frontend (Static)
-   **Netlify / Vercel**: Simply drag and drop the `frontend_static` folder or connect your Git repository and set the publish directory to `frontend_static`.

### Backend (Python)
-   **Render / Railway / Heroku**:
    -   Connect your Git repository.
    -   Set the **Root Directory** to `backend_fastapi` (or configure the build command to `cd backend_fastapi && pip install ...`).
    -   **Build Command**: `pip install -r requirements.txt`
    -   **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
    -   **Environment Variables**: Add `AZURE_TENANT_ID`, `AZURE_CLIENT_ID`, `AZURE_CLIENT_SECRET`, and `EMAIL_SENDER` in the platform's dashboard.
