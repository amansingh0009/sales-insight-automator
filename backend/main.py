import os
from fastapi import FastAPI, File, UploadFile, Form, HTTPException, Depends, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address
from pydantic import EmailStr
from starlette.status import HTTP_400_BAD_REQUEST
import pandas as pd
from dotenv import load_dotenv

from ai_engine import generate_summary
from email_service import send_email
from security import validate_file_size, rate_limiter

load_dotenv()

app = FastAPI()

# CORS configuration
origins = os.getenv("CORS_ORIGINS", "*").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# rate limiting dependency
limiter = rate_limiter()
# attach limiter to app state and add handler (use published handler function)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

@app.post("/analyze")
@limiter.limit("5/minute")
async def analyze(request: Request, file: UploadFile = File(...), email: EmailStr = Form(...)):
    # include request in signature so slowapi can inspect client IP
    # validate file
    validate_file_size(file)

    # parse file
    try:
        content = await file.read()
        if file.filename.lower().endswith(".csv"):
            df = pd.read_csv(pd.io.common.BytesIO(content))
        else:
            df = pd.read_excel(pd.io.common.BytesIO(content))
    except Exception as e:
        raise HTTPException(status_code=HTTP_400_BAD_REQUEST, detail="Failed to parse uploaded file")

    # generate summary with AI
    summary = generate_summary(df)

    # send email (fire and forget)
    try:
        send_email(email, summary)
    except Exception as e:
        # log but still return summary
        print(f"Email error: {e}")

    return JSONResponse({"summary": summary})
