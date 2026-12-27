
import os
import uuid
import logging

from logging.handlers import RotatingFileHandler
from dotenv import load_dotenv
from fastapi import FastAPI, Depends, HTTPException, Security, Request
from fastapi.security import APIKeyHeader
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.privacy.detector import PIIDetector
from app.privacy.masker import PIIMasker
from database import SessionLocal
from models import ConsentRecord

from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from slowapi import _rate_limit_exceeded_handler


# ==========================================
# Load Environment Variables
# ==========================================

load_dotenv()

API_KEY = os.getenv("API_KEY")


# ==========================================
# Security Logging Configuration
# ==========================================

security_logger = logging.getLogger("DPDP-Shield-Security")
security_logger.setLevel(logging.INFO)
security_logger.propagate = False

if not security_logger.handlers:
    file_handler = RotatingFileHandler(
        "security.log",
        maxBytes=5 * 1024 * 1024,
        backupCount=3,
        encoding="utf-8"
    )

    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )

    file_handler.setFormatter(formatter)
    security_logger.addHandler(file_handler)


# ==========================================
# API Key Authentication
# ==========================================

api_key_header = APIKeyHeader(
    name="X-API-Key",
    auto_error=False
)


def verify_api_key(
    request: Request,
    api_key: str = Security(api_key_header)
):
    client_ip = (
        request.client.host
        if request.client
        else "unknown"
    )

    if not API_KEY:
        security_logger.error(
            f"API key is not configured | IP: {client_ip}"
        )

        raise HTTPException(
            status_code=500,
            detail="API key is not configured"
        )

    if api_key != API_KEY:
        security_logger.warning(
            f"Failed API key authentication | "
            f"IP: {client_ip} | Path: {request.url.path}"
        )

        raise HTTPException(
            status_code=401,
            detail="Invalid or missing API Key"
        )

    security_logger.info(
        f"API key authentication successful | "
        f"IP: {client_ip} | Path: {request.url.path}"
    )

    return api_key


# ==========================================
# Rate Limiter Configuration
# ==========================================

limiter = Limiter(key_func=get_remote_address)


# ==========================================
# Initialize FastAPI
# ==========================================

app = FastAPI()

app.state.limiter = limiter


# ==========================================
# Custom Rate Limit Handler
# ==========================================

async def rate_limit_handler(
    request: Request,
    exc: RateLimitExceeded
):
    client_ip = (
        request.client.host
        if request.client
        else "unknown"
    )

    security_logger.warning(
        f"Rate limit exceeded | "
        f"IP: {client_ip} | "
        f"Path: {request.url.path} | "
        f"Limit: {exc.detail}"
    )

    # FIX: Removed await because this handler returns JSONResponse synchronously
    return _rate_limit_exceeded_handler(request, exc)


app.add_exception_handler(
    RateLimitExceeded,
    rate_limit_handler
)


# ==========================================
# Request and Response Security Logging
# ==========================================

@app.middleware("http")
async def log_api_requests(request: Request, call_next):
    client_ip = (
        request.client.host
        if request.client
        else "unknown"
    )

    try:
        response = await call_next(request)

        security_logger.info(
            f"API request | "
            f"Method: {request.method} | "
            f"Path: {request.url.path} | "
            f"IP: {client_ip} | "
            f"Status: {response.status_code}"
        )

        return response

    except Exception:
        security_logger.exception(
            f"API request failed | "
            f"Method: {request.method} | "
            f"Path: {request.url.path} | "
            f"IP: {client_ip}"
        )

        raise


# ==========================================
# Initialize Privacy Services
# ==========================================

detector = PIIDetector()
masker = PIIMasker()


# ==========================================
# Database Dependency
# ==========================================

def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


# ==========================================
# Request Schemas
# ==========================================

class TextRequest(BaseModel):
    text: str


class ConsentRequest(BaseModel):
    user_id: str
    purpose: str
    consent_given: bool


# ==========================================
# Home Endpoint
# ==========================================

@app.get("/")
def home():
    return {
        "message": "Welcome to DPDP-Shield API",
        "status": "running"
    }


# ==========================================
# Detect PII
# Rate Limit: 10 Requests / Minute
# ==========================================

@app.post("/detect")
@limiter.limit("10/minute")
def detect_pii(
    request: Request,
    body: TextRequest,
    api_key: str = Depends(verify_api_key)
):
    results = detector.detect(body.text)

    return {
        "original_text": body.text,
        "detected_pii": results
    }


# ==========================================
# Mask PII
# Rate Limit: 10 Requests / Minute
# ==========================================

@app.post("/mask")
@limiter.limit("10/minute")
def mask_pii(
    request: Request,
    body: TextRequest,
    api_key: str = Depends(verify_api_key)
):
    masked_text = masker.mask(body.text)

    return {
        "original_text": body.text,
        "masked_text": masked_text
    }


# ==========================================
# Health Check
# ==========================================

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "project": "DPDP-Shield"
    }


# ==========================================
# Record User Consent
# Rate Limit: 5 Requests / Minute
# ==========================================

@app.post("/consent")
@limiter.limit("5/minute")
def record_user_consent(
    request: Request,
    body: ConsentRequest,
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_api_key)
):
    consent_record = ConsentRecord(
        consent_id=str(uuid.uuid4()),
        user_id=body.user_id,
        purpose=body.purpose,
        consent_given=body.consent_given
    )

    db.add(consent_record)
    db.commit()
    db.refresh(consent_record)

    return {
        "message": "Consent recorded successfully",
        "consent_record": {
            "consent_id": consent_record.consent_id,
            "user_id": consent_record.user_id,
            "purpose": consent_record.purpose,
            "consent_given": consent_record.consent_given,
            "timestamp": consent_record.timestamp.isoformat()
        }
    }


# ==========================================
# Get User Consent
# ==========================================

@app.get("/consent/{user_id}")
def get_user_consent(
    user_id: str,
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_api_key)
):
    consent_records = (
        db.query(ConsentRecord)
        .filter(ConsentRecord.user_id == user_id)
        .all()
    )

    return {
        "user_id": user_id,
        "consent_records": [
            {
                "consent_id": record.consent_id,
                "user_id": record.user_id,
                "purpose": record.purpose,
                "consent_given": record.consent_given,
                "timestamp": record.timestamp.isoformat()
            }
            for record in consent_records
        ]
    }


# ==========================================
# Erase User Data
# Rate Limit: 5 Requests / Minute
# ==========================================

@app.delete("/erase/{user_id}")
@limiter.limit("5/minute")
def erase_user_data(
    user_id: str,
    request: Request,
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_api_key)
):
    records = (
        db.query(ConsentRecord)
        .filter(ConsentRecord.user_id == user_id)
        .all()
    )

    erased_count = len(records)

    for record in records:
        db.delete(record)

    db.commit()

    return {
        "user_id": user_id,
        "erasure_successful": True,
        "consent_records_erased": erased_count
    }
