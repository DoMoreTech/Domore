from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import contact
from config import settings

app = FastAPI()

# CORS configuration
origins = [
    "http://localhost:5173",
    "http://localhost:3000",
    "http://127.0.0.1:5500",
    "http://localhost:8000",
    "*" # Allow all for simplicity during migration testing
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(contact.router)

@app.get("/")
def read_root():
    return {"message": "DoMoreTech FastAPI is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend_fastapi.main:app", host="0.0.0.0", port=settings.PORT, reload=True)
