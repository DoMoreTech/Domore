# DoMoreTech Web Application

Welcome to the **DoMoreTech** repository. This project consists of a static **HTML/CSS/JS Frontend** and a **Python FastAPI Backend**.

## 🚀 Quick Start

### 1. Backend (FastAPI)
Navigate to `backend_fastapi/` and run:

```bash
# Install dependencies
pip install -r requirements.txt

# Run the server
python -m uvicorn main:app --reload
```
*Server runs at: `http://localhost:8000`*

### 2. Frontend (Static)
Navigate to `docs/` and serve the files:

```bash
python -m http.server 5173
```
*App runs at: `http://localhost:5173`*

---

## 📚 Documentation

For detailed instructions on setup, configuration, API endpoints, and deployment, please refer to the **[Full Documentation](documentation.md)**.

## 🛠 Tech Stack

-   **Frontend**: HTML5, CSS3 (Custom), JavaScript (Vanilla)
-   **Backend**: Python 3, FastAPI, Uvicorn
-   **Email Service**: Microsoft Graph API (Azure AD)
