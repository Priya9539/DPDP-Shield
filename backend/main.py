
from fastapi import FastAPI, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
import uuid

from app.privacy.detector import PIIDetector
from app.privacy.masker import PIIMasker
from database import SessionLocal
from models import ConsentRecord

app = FastAPI(
    title="DPDP-Shield API",
    description="API for detecting and masking Personally Identifiable Information (PII).",
    version="1.0.0"
)

# Initialize privacy services
detector = PIIDetector()
masker = PIIMasker()


# Database dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class TextRequest(BaseModel):
    text: str


class ConsentRequest(BaseModel):
    user_id: str
    purpose: str
    consent_given: bool


@app.get("/")
def home():
    return {
        "message": "Welcome to DPDP-Shield API",
        "status": "running"
    }


@app.post("/detect")
def detect_pii(request: TextRequest):
    results = detector.detect(request.text)

    return {
        "original_text": request.text,
        "detected_pii": results
    }


@app.post("/mask")
def mask_pii(request: TextRequest):
    masked_text = masker.mask(request.text)

    return {
        "original_text": request.text,
        "masked_text": masked_text
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "project": "DPDP-Shield"
    }


@app.post("/consent")
def record_user_consent(
    request: ConsentRequest,
    db: Session = Depends(get_db)
):
    consent_record = ConsentRecord(
        consent_id=str(uuid.uuid4()),
        user_id=request.user_id,
        purpose=request.purpose,
        consent_given=request.consent_given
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


@app.get("/consent/{user_id}")
def get_user_consent(
    user_id: str,
    db: Session = Depends(get_db)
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


@app.delete("/erase/{user_id}")
def erase_user_data(
    user_id: str,
    db: Session = Depends(get_db)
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
