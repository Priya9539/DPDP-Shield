
from fastapi import FastAPI
from pydantic import BaseModel

from app.privacy.detector import PIIDetector
from app.privacy.masker import PIIMasker
from app.privacy.consent_log import ConsentLog
from app.privacy.erasure import ErasureService

app = FastAPI(
    title="DPDP-Shield API",
    description="API for detecting and masking Personally Identifiable Information (PII).",
    version="1.0.0"
)

# Initialize privacy services
detector = PIIDetector()
masker = PIIMasker()
consent_log = ConsentLog()
erasure_service = ErasureService(consent_log)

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
def record_user_consent(request: ConsentRequest):
    consent_record = consent_log.record_consent(
        user_id=request.user_id,
        purpose=request.purpose,
        consent_given=request.consent_given
    )

    return {
        "message": "Consent recorded successfully",
        "consent_record": consent_record
    }


@app.get("/consent/{user_id}")
def get_user_consent(user_id: str):
    consent_records = consent_log.get_user_consent(user_id)

    return {
        "user_id": user_id,
        "consent_records": consent_records
    }

@app.delete("/erase/{user_id}")
def erase_user_data(user_id: str):
    result = erasure_service.erase_user_data(user_id)

    return result

