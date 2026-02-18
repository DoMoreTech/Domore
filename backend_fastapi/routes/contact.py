from fastapi import APIRouter, HTTPException
from models import ContactForm
from services.email_service import send_contact_email

router = APIRouter()

@router.post("/api/contact")
async def submit_contact_form(form_data: ContactForm):
    try:
        await send_contact_email(
            form_data.name,
            form_data.email,
            form_data.company,
            form_data.message
        )
        return {"success": True, "message": "Message received successfully!"}
    except Exception as e:
        print(f"Error sending email: {e}")
        raise HTTPException(status_code=500, detail="Failed to send email")
