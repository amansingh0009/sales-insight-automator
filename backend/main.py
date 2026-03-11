import os
from fastapi import FastAPI, File, UploadFile, Form, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from pydantic import EmailStr
from starlette.status import HTTP_400_BAD_REQUEST
import pandas as pd
from dotenv import load_dotenv

from ai_engine import generate_summary
from email_service import send_email
from security import validate_file_size, rate_limiter

# Load environment variables
load_dotenv()

# Initialize FastAPI app with Swagger metadata
app = FastAPI(
    title="Sales Insight Automator API",
    description="Upload sales data and receive AI-generated summaries via email",
    version="1.0.0"
)

# -----------------------------
# CORS Configuration
# -----------------------------
origins = os.getenv("CORS_ORIGINS", "*").split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------
# Rate Limiting
# -----------------------------
limiter = rate_limiter()
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# -----------------------------
# Root Route (important)
# -----------------------------
@app.get("/")
def root():
    return {"message": "Sales Insight Automator API is running"}

# -----------------------------
# Health Check Route
# -----------------------------
@app.get("/health")
def health_check():
    return {"status": "healthy"}

# -----------------------------
# Analyze Endpoint
# -----------------------------
@app.post("/analyze")
@limiter.limit("5/minute")
async def analyze(
    request: Request,
    file: UploadFile = File(...),
    email: EmailStr = Form(...)
):

    # Validate file size
    validate_file_size(file)

    # Parse uploaded file
    try:
        content = await file.read()

        if file.filename.lower().endswith(".csv"):
            df = pd.read_csv(pd.io.common.BytesIO(content))
        elif file.filename.lower().endswith(".xlsx"):
            df = pd.read_excel(pd.io.common.BytesIO(content))
        else:
            raise HTTPException(
                status_code=HTTP_400_BAD_REQUEST,
                detail="Only CSV or XLSX files are allowed"
            )

    except Exception:
        raise HTTPException(
            status_code=HTTP_400_BAD_REQUEST,
            detail="Failed to parse uploaded file"
        )

    # Generate AI summary
    summary = generate_summary(df)

    # Send email
    try:
        send_email(email, summary)
    except Exception as e:
        print(f"Email error: {e}")

    return JSONResponse({
        "message": "Analysis completed",
        "summary": summary
    })