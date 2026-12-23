
from datetime import datetime, timezone
import uuid


class ConsentLog:
    def __init__(self):
        self.logs = []

    def record_consent(
        self,
        user_id: str,
        purpose: str,
        consent_given: bool
    ):
        consent_record = {
            "consent_id": str(uuid.uuid4()),
            "user_id": user_id,
            "purpose": purpose,
            "consent_given": consent_given,
            "timestamp": datetime.now(timezone.utc).isoformat()
        }

        self.logs.append(consent_record)

        return consent_record

    def get_user_consent(self, user_id: str):
        return [
            record
            for record in self.logs
            if record["user_id"] == user_id
        ]
